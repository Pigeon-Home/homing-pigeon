"""Homing Pigeon Executa plugin.

A JSON-RPC 2.0 over stdio plugin for the Anna Agent. The Agent spawns
this process; the plugin answers ``initialize``, ``describe``,
``invoke`` and ``health`` requests, one JSON object per line, until
stdin reaches EOF.

The plugin drives the REAL Homing Pigeon runner installed on this
machine as a subprocess. It never uses a shell, never accepts job
content, and passes only fixed, validated arguments:

- ``runner_status``  -> ``[runner, --version]`` plus discovery facts.
- ``run_poll_cycle`` -> ``[runner, --config, CFG, --once]`` with
  optional ``--drain N`` / ``--drain-seconds T`` / ``--dry-run``.
- ``runner_posture`` -> ``[runner, --config, CFG, --posture]``.

Version 0.2.0 adds the Anna pipe tools (the dispatch Executa of
anna-pipe-research-2026-11-25.md section 4.3), siblings of the three
above in this same plugin:

- ``dispatch_job`` -> POST {bridge}/dispatch {kind, script?, timeout_sec?}
- ``check_jobs``   -> GET {bridge}/jobs[/<id>]
- ``ask_oracle``   -> POST {bridge}/oracle {job_id, query}

The bridge is the hosted Canoe signing endpoint: it holds the
tenant's shared secret server side, composes and signs the job, and
posts it to the hosted queue. This plugin never holds that secret,
never composes a job, and never sees a full result: it sends a plain
intent with the user's Canoe credential (injected per invoke in
``context.credentials``, never visible to the model, never a tool
argument) and returns only what the bridge returns, which is
already the result policy's view. A finished clock/full view also
carries a ``_display`` block so the Anna chat renders the runner's
own words byte for byte.

stdout carries protocol only; all logging goes to stderr. The config
file's contents are never read: only its existence is checked.
"""

import copy
import json
import os
import platform
import subprocess
import sys
import urllib.error
import urllib.request

PLUGIN_NAME = "homing-pigeon"
PLUGIN_VERSION = "0.2.0"

CANOE_CREDENTIAL = "HOMING_PIGEON_CANOE_KEY"
DEFAULT_BRIDGE_URL = "https://canoe.pigeon-home.ai/bridge"

TAIL_LIMIT = 8000

# JSON-RPC 2.0 error codes.
ERR_PARSE = -32700
ERR_INVALID_REQUEST = -32600
ERR_METHOD_NOT_FOUND = -32601
ERR_INVALID_PARAMS = -32602
ERR_INTERNAL = -32603

ALLOWED_PARAM_TYPES = {"string", "integer", "number", "boolean", "array", "object"}


def log(message):
    """All diagnostics go to stderr; stdout is protocol only."""
    try:
        sys.stderr.write("[homing-pigeon-executa] %s\n" % message)
        sys.stderr.flush()
    except Exception:
        pass


# ---------------------------------------------------------------------------
# Tool manifest (returned bare as the `describe` result)
# ---------------------------------------------------------------------------

TOOL_MANIFEST = {
    "version": PLUGIN_VERSION,
    "description": (
        "Homing Pigeon: wakes the Homing Pigeon runner installed on "
        "this machine for one bounded poll cycle. The runner polls its "
        "mailbox, verifies the signature on every job, runs signed "
        "jobs, and sends signed results back. Nothing runs between "
        "poll cycles."
    ),
    "tools": [
        {
            "name": "runner_status",
            "description": (
                "Report whether the Homing Pigeon runner is installed "
                "on this machine: whether its config file and program "
                "were found, where they are, and the runner's version "
                "string. Read-only; never reads the config's contents."
            ),
            "parameters": [
                {
                    "name": "config_path",
                    "type": "string",
                    "description": (
                        "Optional explicit path to the runner's config "
                        "file. Defaults to the HOMING_PIGEON_CONFIG "
                        "environment variable, then the standard "
                        "install location."
                    ),
                    "required": False,
                }
            ],
            "timeout": 60,
        },
        {
            "name": "run_poll_cycle",
            "description": (
                "Start the installed Homing Pigeon runner for one "
                "bounded poll cycle: it polls its mailbox, verifies "
                "signatures, runs any signed jobs waiting there, and "
                "sends signed results. Returns the exit code and the "
                "tails of the runner's output. If the runner or its "
                "config is not installed, returns success=false with "
                "an explanation instead of raising."
            ),
            "parameters": [
                {
                    "name": "drain_jobs",
                    "type": "integer",
                    "description": (
                        "Optional cap on how many jobs this cycle may "
                        "drain, 0 to 100. 0 (the default) means no "
                        "explicit cap is passed."
                    ),
                    "required": False,
                },
                {
                    "name": "drain_seconds",
                    "type": "integer",
                    "description": (
                        "Optional cap on how many seconds this cycle "
                        "may spend draining, 0 to 3600. 0 (the "
                        "default) means no explicit cap is passed."
                    ),
                    "required": False,
                },
                {
                    "name": "dry_run",
                    "type": "boolean",
                    "description": (
                        "Optional. When true, the runner performs a "
                        "dry run: it checks the mailbox without "
                        "executing jobs."
                    ),
                    "required": False,
                },
                {
                    "name": "timeout_seconds",
                    "type": "integer",
                    "description": (
                        "How long to let the poll cycle run before "
                        "stopping it, 30 to 3600 seconds. Default 600."
                    ),
                    "required": False,
                },
            ],
            "timeout": 3600,
        },
        {
            "name": "runner_posture",
            "description": (
                "Return the runner's read-only posture report "
                "(--posture): its security posture as the runner "
                "itself states it. Needs no mailbox."
            ),
            "parameters": [
                {
                    "name": "config_path",
                    "type": "string",
                    "description": (
                        "Optional explicit path to the runner's config "
                        "file. Defaults to the HOMING_PIGEON_CONFIG "
                        "environment variable, then the standard "
                        "install location."
                    ),
                    "required": False,
                }
            ],
            "timeout": 60,
        },
        {
            "name": "dispatch_job",
            "description": (
                "Dispatch a job to the user's own runner through the "
                "hosted Canoe bridge: the bridge composes and signs "
                "the job server side and queues it for the runner. "
                "kind is 'ping', 'clock', or 'exec' (exec needs a "
                "script the user supplied). Returns only a job_id "
                "and state 'queued': a job is asynchronous, no result "
                "is promised synchronously, ever. Use check_jobs to "
                "learn the outcome."
            ),
            "parameters": [
                {
                    "name": "kind",
                    "type": "string",
                    "description": "One of 'ping', 'clock', 'exec'.",
                    "required": True,
                },
                {
                    "name": "script",
                    "type": "string",
                    "description": (
                        "The script to run; required for kind 'exec', "
                        "ignored otherwise."
                    ),
                    "required": False,
                },
                {
                    "name": "timeout_sec",
                    "type": "integer",
                    "description": (
                        "Optional job timeout in seconds, 1 to 3600."
                    ),
                    "required": False,
                },
            ],
            "timeout": 60,
        },
        {
            "name": "check_jobs",
            "description": (
                "Check jobs dispatched through the bridge. With a "
                "job_id, returns that job's state and, when done, the "
                "verified result view the bridge computed (attested "
                "by default for exec jobs; the full reading for ping "
                "and clock jobs, also rendered verbatim in a "
                "_display block). Without a job_id, lists the user's "
                "dispatched jobs and their states. A job that has "
                "not finished is reported as queued; never invent a "
                "result or a clock reading."
            ),
            "parameters": [
                {
                    "name": "job_id",
                    "type": "string",
                    "description": "Optional job id from dispatch_job.",
                    "required": False,
                }
            ],
            "timeout": 60,
        },
        {
            "name": "ask_oracle",
            "description": (
                "Ask one declared Oracle query about a finished job's "
                "verified result (for example 'attest:exit_zero'). "
                "The bridge answers with an HMAC signed attestation, "
                "filtered to the job's result view: under the "
                "attested view, grep and tail queries are refused."
            ),
            "parameters": [
                {
                    "name": "job_id",
                    "type": "string",
                    "description": "The job id from dispatch_job.",
                    "required": True,
                },
                {
                    "name": "query",
                    "type": "string",
                    "description": (
                        "A declared query: attest:PREDICATE, tail[:N], "
                        "or grep:PATTERN."
                    ),
                    "required": True,
                },
            ],
            "timeout": 60,
        },
    ],
    "credentials": [
        {
            "name": CANOE_CREDENTIAL,
            "description": (
                "The user's Canoe credential for the Homing Pigeon "
                "bridge. Injected per invoke; never a tool argument, "
                "never shown to the model."
            ),
            "sensitive": True,
            "required": False,
        }
    ],
    "host_capabilities": [],
}

TOOL_NAMES = {tool["name"] for tool in TOOL_MANIFEST["tools"]}


class ToolError(Exception):
    """A tool-level failure, reported as {success: false, error: ...}."""


# ---------------------------------------------------------------------------
# Discovery of the installed runner and its config
# ---------------------------------------------------------------------------

def find_config(explicit=None):
    """Locate the runner's config file path (existence checked by callers).

    Order: explicit argument, HOMING_PIGEON_CONFIG, then the standard
    install location for the platform. The file is never opened here.
    """
    if explicit:
        return explicit
    env = os.environ.get("HOMING_PIGEON_CONFIG")
    if env:
        return env
    if os.name == "nt":
        drive = os.environ.get("SystemDrive", "C:")
        return os.path.join(drive + "\\", "homing-pigeon", "config.json")
    return os.path.join(os.path.expanduser("~"), ".homing-pigeon", "config.json")


def _runner_candidates():
    if os.name == "nt":
        drive = os.environ.get("SystemDrive", "C:")
        root = drive + "\\"
        return [
            os.path.join(root, "homing-pigeon", "bin", "homing-pigeon.exe"),
            os.path.join(root, "homing-pigeon", "homing-pigeon.exe"),
        ]
    home = os.path.expanduser("~")
    return [
        os.path.join(home, ".homing-pigeon", "homing-pigeon"),
        os.path.join(home, ".homing-pigeon", "bin", "homing-pigeon"),
        os.path.join(home, ".homing-pigeon", "runner.py"),
    ]


def find_runner():
    """Locate the runner program.

    HOMING_PIGEON_RUNNER wins when set (returned even if the file is
    missing, so status can report the path). Otherwise the first
    existing standard candidate, or None.
    """
    env = os.environ.get("HOMING_PIGEON_RUNNER")
    if env:
        return env
    for candidate in _runner_candidates():
        if os.path.isfile(candidate):
            return candidate
    return None


def runner_command(runner_path):
    """Build the argv prefix for the runner. A .py runner runs under
    the current interpreter; anything else is executed directly."""
    if runner_path and runner_path.lower().endswith(".py"):
        return [sys.executable, runner_path]
    return [runner_path]


# ---------------------------------------------------------------------------
# Subprocess helper (argument list only, never a shell)
# ---------------------------------------------------------------------------

def _as_text(value):
    if value is None:
        return ""
    if isinstance(value, bytes):
        return value.decode("utf-8", "replace")
    return value


def _tail(text):
    if text is None:
        return ""
    if len(text) > TAIL_LIMIT:
        return text[-TAIL_LIMIT:]
    return text


def _run(argv, timeout_seconds):
    """Run argv with a timeout. Returns a dict with exit_code (None on
    timeout or start failure), stdout, stderr, timed_out, error."""
    try:
        proc = subprocess.run(
            argv,
            capture_output=True,
            text=True,
            timeout=timeout_seconds,
        )
        return {
            "exit_code": proc.returncode,
            "stdout": proc.stdout or "",
            "stderr": proc.stderr or "",
            "timed_out": False,
            "error": None,
        }
    except subprocess.TimeoutExpired as exc:
        return {
            "exit_code": None,
            "stdout": _as_text(exc.stdout),
            "stderr": _as_text(exc.stderr),
            "timed_out": True,
            "error": None,
        }
    except OSError as exc:
        return {
            "exit_code": None,
            "stdout": "",
            "stderr": "",
            "timed_out": False,
            "error": str(exc),
        }


def _require_install(config_path):
    """Resolve (runner_path, cfg) or raise ToolError with a plain
    explanation when the runner or its config is not installed."""
    runner_path = find_runner()
    if not runner_path or not os.path.isfile(runner_path):
        raise ToolError(
            "Homing Pigeon runner is not installed on this machine: "
            "no runner program was found."
        )
    cfg = find_config(config_path)
    if not cfg or not os.path.isfile(cfg):
        raise ToolError(
            "Homing Pigeon config not found at %s: the runner does "
            "not appear to be installed or set up on this machine." % cfg
        )
    return runner_path, cfg


def _run_result(res):
    """Shape a _run outcome into the standard tool result."""
    result = {
        "success": res["exit_code"] == 0,
        "exit_code": res["exit_code"],
        "timed_out": res["timed_out"],
        "stdout_tail": _tail(res["stdout"]),
        "stderr_tail": _tail(res["stderr"]),
    }
    if res["error"]:
        result["success"] = False
        result["error"] = "Could not start the runner: %s" % res["error"]
    elif res["timed_out"]:
        result["error"] = "The runner did not finish within the time limit."
    return result


# ---------------------------------------------------------------------------
# Argument validation
# ---------------------------------------------------------------------------

def _int_arg(args, name, default, lo, hi):
    value = args.get(name, default)
    if isinstance(value, bool) or not isinstance(value, int):
        raise ToolError(
            "%s must be an integer between %d and %d." % (name, lo, hi)
        )
    if value < lo or value > hi:
        raise ToolError(
            "%s must be an integer between %d and %d." % (name, lo, hi)
        )
    return value


def _bool_arg(args, name, default=False):
    value = args.get(name, default)
    if not isinstance(value, bool):
        raise ToolError("%s must be a boolean." % name)
    return value


def _str_arg(args, name):
    value = args.get(name)
    if value is not None and not isinstance(value, str):
        raise ToolError("%s must be a string." % name)
    return value


# ---------------------------------------------------------------------------
# Tools
# ---------------------------------------------------------------------------

def tool_runner_status(args):
    cfg = find_config(_str_arg(args, "config_path"))
    config_present = bool(cfg) and os.path.isfile(cfg)
    runner_path = find_runner()
    runner_present = bool(runner_path) and os.path.isfile(runner_path)
    version = None
    if runner_present:
        res = _run(runner_command(runner_path) + ["--version"], 10)
        if res["exit_code"] == 0 and res["stdout"].strip():
            version = res["stdout"].strip().splitlines()[0].strip()
    return {
        "installed": bool(runner_present and config_present),
        "config_present": bool(config_present),
        "config_path": cfg,
        "runner_present": bool(runner_present),
        "runner_path": runner_path,
        "version": version,
        "platform": sys.platform,
    }


def tool_run_poll_cycle(args):
    try:
        drain_jobs = _int_arg(args, "drain_jobs", 0, 0, 100)
        drain_seconds = _int_arg(args, "drain_seconds", 0, 0, 3600)
        dry_run = _bool_arg(args, "dry_run", False)
        timeout_seconds = _int_arg(args, "timeout_seconds", 600, 30, 3600)
        runner_path, cfg = _require_install(_str_arg(args, "config_path"))
    except ToolError as exc:
        # A clear failure result, never an exception: the caller is a
        # model that needs to be told plainly what is missing.
        return {"success": False, "error": str(exc)}
    argv = runner_command(runner_path) + ["--config", cfg, "--once"]
    if drain_jobs > 0:
        argv += ["--drain", str(drain_jobs)]
    if drain_seconds > 0:
        argv += ["--drain-seconds", str(drain_seconds)]
    if dry_run:
        argv += ["--dry-run"]
    log("run_poll_cycle: %s" % " ".join(argv[1:] if len(argv) > 1 else argv))
    res = _run(argv, timeout_seconds)
    return _run_result(res)


def tool_runner_posture(args):
    try:
        runner_path, cfg = _require_install(_str_arg(args, "config_path"))
    except ToolError as exc:
        return {"success": False, "error": str(exc)}
    argv = runner_command(runner_path) + ["--config", cfg, "--posture"]
    res = _run(argv, 60)
    return _run_result(res)


# ---------------------------------------------------------------------------
# The dispatch tools: HTTPS to the Canoe bridge
# ---------------------------------------------------------------------------

# Credentials of the invoke currently being handled, taken from the
# invoke params' context (the Executa credential channel). Set by
# _handle_invoke for the duration of one call; never logged, never
# returned.
_INVOKE_CREDENTIALS = {}


def _canoe_credential():
    creds = _INVOKE_CREDENTIALS or {}
    for key in (CANOE_CREDENTIAL, CANOE_CREDENTIAL.lower(), "canoe_key"):
        value = creds.get(key)
        if isinstance(value, str) and value:
            return value
    env = os.environ.get(CANOE_CREDENTIAL)
    return env if env else None


def _bridge_url():
    url = os.environ.get("HOMING_PIGEON_BRIDGE_URL") or DEFAULT_BRIDGE_URL
    return url.rstrip("/")


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


_BRIDGE_OPENER = urllib.request.build_opener(_NoRedirect)


def _bridge_call(method, path, body=None):
    """One HTTPS call to the bridge with the injected Canoe
    credential. Returns the parsed JSON object; raises ToolError
    with a plain explanation on any failure."""
    credential = _canoe_credential()
    if not credential:
        raise ToolError(
            "No Canoe credential is available: the user has not "
            "pasted their Homing Pigeon Canoe key into this app's "
            "credential settings yet."
        )
    data = None
    headers = {
        "Authorization": "Bearer " + credential,
        "User-Agent": "homing-pigeon-executa/0.2.0",
    }
    if body is not None:
        data = json.dumps(body).encode("utf-8")
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(
        _bridge_url() + path, method=method, data=data, headers=headers
    )
    try:
        with _BRIDGE_OPENER.open(req, timeout=20) as resp:
            text = resp.read().decode("utf-8", "replace")
    except urllib.error.HTTPError as exc:
        text = exc.read().decode("utf-8", "replace")
        try:
            detail = json.loads(text).get("error") or text[:200]
        except (ValueError, AttributeError):
            detail = text[:200]
        raise ToolError("The bridge answered HTTP %s: %s" % (exc.code, detail))
    except (urllib.error.URLError, OSError) as exc:
        raise ToolError("Could not reach the bridge: %s" % exc)
    try:
        parsed = json.loads(text)
    except ValueError:
        raise ToolError("The bridge answered with non-JSON text.")
    if not isinstance(parsed, dict):
        raise ToolError("The bridge answered with a non-object JSON value.")
    return parsed


def _display_for(view):
    """The verbatim _display text for a finished job's view: the
    runner's own words for a full view, the bridge's verification
    verdict for an attested one."""
    if not isinstance(view, dict):
        return None
    if view.get("view") == "full" and isinstance(view.get("stdout"), str):
        return view["stdout"].rstrip("\n")
    if view.get("view") == "attested":
        return (
            "Verified result (attested view): exit_code=%s "
            "success=%s output_digest=%s"
            % (view.get("exit_code"), view.get("success"),
               view.get("output_digest"))
        )
    return None


def tool_dispatch_job(args):
    kind = _str_arg(args, "kind")
    if kind not in ("ping", "clock", "exec"):
        return {"success": False,
                "error": "kind must be one of 'ping', 'clock', 'exec'."}
    body = {"kind": kind}
    script = _str_arg(args, "script")
    if kind == "exec":
        if not script or not script.strip():
            return {"success": False,
                    "error": "exec jobs need a script the user supplied."}
        body["script"] = script
    if args.get("timeout_sec") is not None:
        body["timeout_sec"] = _int_arg(args, "timeout_sec", 300, 1, 3600)
    try:
        answered = _bridge_call("POST", "/dispatch", body)
    except ToolError as exc:
        return {"success": False, "error": str(exc)}
    return {
        "success": True,
        "job_id": answered.get("job_id"),
        "state": answered.get("state", "queued"),
    }


def tool_check_jobs(args):
    job_id = _str_arg(args, "job_id")
    try:
        if job_id:
            answered = _bridge_call("GET", "/jobs/" + job_id)
            rows = [answered]
        else:
            answered = _bridge_call("GET", "/jobs")
            rows = answered.get("jobs") or []
    except ToolError as exc:
        return {"success": False, "error": str(exc)}
    for row in rows:
        if isinstance(row, dict) and row.get("state") == "done":
            display = _display_for(row.get("view"))
            if display is not None:
                row["_display"] = display
    if job_id:
        result = {"success": True}
        result.update(rows[0] if rows else {})
        return result
    return {"success": True, "jobs": rows}


def tool_ask_oracle(args):
    job_id = _str_arg(args, "job_id")
    query = _str_arg(args, "query")
    if not job_id or not query:
        return {"success": False,
                "error": "ask_oracle needs a job_id and a query."}
    try:
        answered = _bridge_call(
            "POST", "/oracle", {"job_id": job_id, "query": query}
        )
    except ToolError as exc:
        return {"success": False, "error": str(exc)}
    return {"success": True, "attestation": answered.get("attestation")}


TOOL_IMPLEMENTATIONS = {
    "runner_status": tool_runner_status,
    "run_poll_cycle": tool_run_poll_cycle,
    "runner_posture": tool_runner_posture,
    "dispatch_job": tool_dispatch_job,
    "check_jobs": tool_check_jobs,
    "ask_oracle": tool_ask_oracle,
}


# ---------------------------------------------------------------------------
# JSON-RPC plumbing
# ---------------------------------------------------------------------------

def _result_response(request_id, result):
    return {"jsonrpc": "2.0", "id": request_id, "result": result}


def _error_response(request_id, code, message):
    return {
        "jsonrpc": "2.0",
        "id": request_id,
        "error": {"code": code, "message": message},
    }


def _handle_invoke(request_id, params):
    if not isinstance(params, dict):
        return _error_response(
            request_id, ERR_INVALID_PARAMS, "invoke params must be an object."
        )
    tool_name = None
    for key in ("tool", "tool_name", "name", "tool_id"):
        if isinstance(params.get(key), str):
            tool_name = params[key]
            break
    if not tool_name:
        return _error_response(
            request_id,
            ERR_INVALID_PARAMS,
            "invoke params must name a tool ('tool', 'tool_name' or 'name').",
        )
    if tool_name not in TOOL_IMPLEMENTATIONS:
        return _error_response(
            request_id,
            ERR_INVALID_PARAMS,
            "Unknown tool: %s" % tool_name,
        )
    arguments = {}
    found_args = False
    for key in ("arguments", "args", "parameters"):
        if key in params:
            found_args = True
            raw = params[key]
            if isinstance(raw, str):
                try:
                    raw = json.loads(raw)
                except ValueError:
                    raw = None
            if isinstance(raw, dict):
                arguments = raw
            else:
                return _error_response(
                    request_id,
                    ERR_INVALID_PARAMS,
                    "Tool arguments must be an object.",
                )
            break
    if not found_args:
        arguments = {}
    # The credential channel: per-invoke context the model never
    # sees. Accepted shapes: params.context.credentials, or a
    # top-level params.credentials map.
    global _INVOKE_CREDENTIALS
    context = params.get("context")
    creds = {}
    if isinstance(context, dict) and isinstance(context.get("credentials"), dict):
        creds = context["credentials"]
    elif isinstance(params.get("credentials"), dict):
        creds = params["credentials"]
    _INVOKE_CREDENTIALS = creds
    try:
        result = TOOL_IMPLEMENTATIONS[tool_name](arguments)
    except ToolError as exc:
        return _result_response(
            request_id, {"success": False, "error": str(exc)}
        )
    return _result_response(request_id, result)


def handle_request(request):
    """Dispatch one parsed request object; returns a response dict."""
    if not isinstance(request, dict):
        return _error_response(
            None, ERR_INVALID_REQUEST, "Request must be a JSON object."
        )
    request_id = request.get("id")
    method = request.get("method")
    if method == "initialize":
        return _result_response(
            request_id,
            {
                "protocolVersion": "2.0",
                "serverInfo": {
                    "name": PLUGIN_NAME,
                    "version": PLUGIN_VERSION,
                },
                "capabilities": {
                    "describe": True,
                    "invoke": True,
                    "health": True,
                    "tools": sorted(TOOL_NAMES),
                },
            },
        )
    if method == "describe":
        return _result_response(request_id, copy.deepcopy(TOOL_MANIFEST))
    if method in ("health", "ping"):
        return _result_response(
            request_id,
            {
                "ok": True,
                "status": "ok",
                "name": PLUGIN_NAME,
                "version": PLUGIN_VERSION,
                "platform": platform.system(),
            },
        )
    if method == "invoke":
        return _handle_invoke(request_id, request.get("params"))
    return _error_response(
        request_id, ERR_METHOD_NOT_FOUND, "Method not found: %s" % method
    )


def _send(response):
    sys.stdout.write(json.dumps(response) + "\n")
    sys.stdout.flush()


def main():
    log("starting (version %s)" % PLUGIN_VERSION)
    for raw_line in sys.stdin:
        line = raw_line.strip()
        if not line:
            continue
        try:
            request = json.loads(line)
        except ValueError as exc:
            _send(
                _error_response(
                    None, ERR_PARSE, "Parse error: %s" % exc
                )
            )
            continue
        try:
            response = handle_request(request)
        except Exception as exc:  # never let one line kill the loop
            log("internal error: %r" % (exc,))
            request_id = request.get("id") if isinstance(request, dict) else None
            response = _error_response(
                request_id, ERR_INTERNAL, "Internal error: %s" % exc
            )
        if response is not None:
            _send(response)
    log("stdin EOF; exiting")
    return 0


if __name__ == "__main__":
    sys.exit(main())
