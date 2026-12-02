"""Tests for the Homing Pigeon Executa plugin.

Stdlib only (unittest). Run from the executa folder:

    python3 -m unittest discover -s ./tests -v
"""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

EXECUTA_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(EXECUTA_DIR))

from homing_pigeon_executa import plugin  # noqa: E402

ALLOWED_TYPES = {"string", "integer", "number", "boolean", "array", "object"}

FAKE_RUNNER = '''
import json, os, sys
record = os.environ.get("FAKE_RUNNER_RECORD")
if record:
    with open(record, "a", encoding="utf-8") as fh:
        fh.write(json.dumps(sys.argv[1:]) + "\\n")
if "--version" in sys.argv:
    print("homing-pigeon 9.9.9-test")
elif "--posture" in sys.argv:
    print("posture: fake, all good")
else:
    print("fake poll cycle complete")
sys.exit(0)
'''


def rpc(request_id, method, params=None):
    req = {"jsonrpc": "2.0", "id": request_id, "method": method}
    if params is not None:
        req["params"] = params
    return req


class DescribeShapeTests(unittest.TestCase):
    def test_describe_returns_bare_manifest_with_six_tools(self):
        resp = plugin.handle_request(rpc(1, "describe"))
        self.assertIn("result", resp)
        result = resp["result"]
        # Bare manifest: the manifest fields sit directly on the result.
        self.assertEqual(result["version"], "0.2.0")
        self.assertIn("description", result)
        self.assertNotIn("manifest", result)
        self.assertNotIn("success", result)
        names = [t["name"] for t in result["tools"]]
        self.assertEqual(
            sorted(names),
            ["ask_oracle", "check_jobs", "dispatch_job",
             "run_poll_cycle", "runner_posture", "runner_status"],
        )

    def test_describe_parameters_are_lists_of_allowed_types(self):
        resp = plugin.handle_request(rpc(2, "describe"))
        for tool in resp["result"]["tools"]:
            self.assertIsInstance(tool["parameters"], list)
            self.assertIn("timeout", tool)
            for param in tool["parameters"]:
                self.assertIn(param["type"], ALLOWED_TYPES)
                self.assertIn("name", param)
                self.assertIn("description", param)
                self.assertIn("required", param)

    def test_describe_timeouts(self):
        resp = plugin.handle_request(rpc(3, "describe"))
        timeouts = {t["name"]: t["timeout"] for t in resp["result"]["tools"]}
        self.assertEqual(timeouts["runner_status"], 60)
        self.assertEqual(timeouts["run_poll_cycle"], 3600)
        self.assertEqual(timeouts["runner_posture"], 60)
        self.assertEqual(timeouts["dispatch_job"], 60)
        self.assertEqual(timeouts["check_jobs"], 60)
        self.assertEqual(timeouts["ask_oracle"], 60)

    def test_initialize_and_health(self):
        init = plugin.handle_request(rpc(4, "initialize"))
        self.assertIn("capabilities", init["result"])
        health = plugin.handle_request(rpc(5, "health"))
        self.assertTrue(health["result"]["ok"])

    def test_unknown_method_is_jsonrpc_error(self):
        resp = plugin.handle_request(rpc(6, "teleport"))
        self.assertIn("error", resp)
        self.assertEqual(resp["error"]["code"], -32601)

    def test_unknown_tool_is_jsonrpc_error(self):
        resp = plugin.handle_request(
            rpc(7, "invoke", {"tool": "launch_missiles", "arguments": {}})
        )
        self.assertIn("error", resp)

    def test_invoke_accepts_alternate_param_shapes(self):
        env = {
            "HOMING_PIGEON_RUNNER": "/nonexistent/homing-pigeon",
            "HOMING_PIGEON_CONFIG": "/nonexistent/config.json",
        }
        with mock.patch.dict(os.environ, env):
            for params in (
                {"tool": "runner_status", "arguments": {}},
                {"name": "runner_status", "arguments": {}},
                {"tool_name": "runner_status", "args": {}},
            ):
                resp = plugin.handle_request(rpc(8, "invoke", params))
                self.assertIn("result", resp, params)
                self.assertFalse(resp["result"]["installed"])


class StdioLoopTests(unittest.TestCase):
    def run_plugin(self, lines, env_extra):
        env = dict(os.environ)
        env["PYTHONPATH"] = str(EXECUTA_DIR) + os.pathsep + env.get(
            "PYTHONPATH", ""
        )
        env.update(env_extra)
        return subprocess.run(
            [sys.executable, "-m", "homing_pigeon_executa.plugin"],
            input="\n".join(lines) + "\n",
            capture_output=True,
            text=True,
            timeout=60,
            cwd=str(EXECUTA_DIR),
            env=env,
        )

    def test_loop_answers_in_order_and_exits_cleanly_on_eof(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = {
                "HOMING_PIGEON_RUNNER": os.path.join(tmp, "no-runner"),
                "HOMING_PIGEON_CONFIG": os.path.join(tmp, "no-config.json"),
            }
            lines = [
                json.dumps(rpc(1, "initialize")),
                json.dumps(rpc(2, "describe")),
                json.dumps(
                    rpc(3, "invoke", {"tool": "runner_status", "arguments": {}})
                ),
            ]
            proc = self.run_plugin(lines, env)
            self.assertEqual(proc.returncode, 0, proc.stderr)
            out_lines = [ln for ln in proc.stdout.splitlines() if ln.strip()]
            self.assertEqual(len(out_lines), 3, proc.stdout)
            responses = [json.loads(ln) for ln in out_lines]
            self.assertEqual([r["id"] for r in responses], [1, 2, 3])
            for resp in responses:
                self.assertIn("result", resp)
            self.assertFalse(responses[2]["result"]["installed"])

    def test_malformed_line_yields_error_and_loop_continues(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = {
                "HOMING_PIGEON_RUNNER": os.path.join(tmp, "no-runner"),
                "HOMING_PIGEON_CONFIG": os.path.join(tmp, "no-config.json"),
            }
            lines = ["this is not json", json.dumps(rpc(7, "describe"))]
            proc = self.run_plugin(lines, env)
            self.assertEqual(proc.returncode, 0, proc.stderr)
            out_lines = [ln for ln in proc.stdout.splitlines() if ln.strip()]
            self.assertEqual(len(out_lines), 2, proc.stdout)
            first = json.loads(out_lines[0])
            self.assertIn("error", first)
            self.assertEqual(first["error"]["code"], -32700)
            second = json.loads(out_lines[1])
            self.assertEqual(second["id"], 7)
            self.assertIn("tools", second["result"])


class FakeRunnerTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = Path(self.tmp.name)
        self.fake = root / "fake_runner.py"
        self.fake.write_text(FAKE_RUNNER, encoding="utf-8")
        self.cfg = root / "config.json"
        self.cfg.write_text("{}", encoding="utf-8")
        self.record = root / "argv-record.jsonl"
        env = {
            "HOMING_PIGEON_RUNNER": str(self.fake),
            "HOMING_PIGEON_CONFIG": str(self.cfg),
            "FAKE_RUNNER_RECORD": str(self.record),
        }
        self.env_patch = mock.patch.dict(os.environ, env)
        self.env_patch.start()
        self.addCleanup(self.env_patch.stop)

    def recorded_argv(self):
        lines = self.record.read_text(encoding="utf-8").splitlines()
        return [json.loads(ln) for ln in lines]

    def test_runner_status_reports_installed_and_version(self):
        result = plugin.tool_runner_status({})
        self.assertTrue(result["installed"])
        self.assertTrue(result["config_present"])
        self.assertTrue(result["runner_present"])
        self.assertEqual(result["runner_path"], str(self.fake))
        self.assertEqual(result["config_path"], str(self.cfg))
        self.assertEqual(result["version"], "homing-pigeon 9.9.9-test")
        # The fake was asked only for its version.
        self.assertEqual(self.recorded_argv(), [["--version"]])

    def test_run_poll_cycle_exact_argv(self):
        result = plugin.tool_run_poll_cycle({})
        self.assertTrue(result["success"])
        self.assertEqual(result["exit_code"], 0)
        self.assertFalse(result["timed_out"])
        self.assertIn("fake poll cycle complete", result["stdout_tail"])
        self.assertEqual(
            self.recorded_argv(),
            [["--config", str(self.cfg), "--once"]],
        )

    def test_run_poll_cycle_drain_flags(self):
        result = plugin.tool_run_poll_cycle(
            {
                "drain_jobs": 5,
                "drain_seconds": 30,
                "dry_run": True,
                "timeout_seconds": 60,
            }
        )
        self.assertTrue(result["success"])
        self.assertEqual(
            self.recorded_argv(),
            [
                [
                    "--config",
                    str(self.cfg),
                    "--once",
                    "--drain",
                    "5",
                    "--drain-seconds",
                    "30",
                    "--dry-run",
                ]
            ],
        )

    def test_runner_posture_argv_and_output(self):
        result = plugin.tool_runner_posture({})
        self.assertTrue(result["success"])
        self.assertEqual(result["exit_code"], 0)
        self.assertIn("posture: fake", result["stdout_tail"])
        self.assertEqual(
            self.recorded_argv(),
            [["--config", str(self.cfg), "--posture"]],
        )

    def test_no_shell_is_used(self):
        source = (
            EXECUTA_DIR / "homing_pigeon_executa" / "plugin.py"
        ).read_text(encoding="utf-8")
        self.assertNotIn("shell=True", source)
        self.assertNotIn("os.system", source)
        self.assertNotIn("os.popen", source)
        self.assertNotIn("shell=True", source.replace(" ", ""))


class NotInstalledTests(unittest.TestCase):
    def test_run_poll_cycle_without_runner_returns_failure_not_exception(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = Path(tmp) / "config.json"
            cfg.write_text("{}", encoding="utf-8")
            env = {
                "HOMING_PIGEON_RUNNER": os.path.join(tmp, "missing-runner"),
                "HOMING_PIGEON_CONFIG": str(cfg),
            }
            with mock.patch.dict(os.environ, env):
                result = plugin.tool_run_poll_cycle({})
            self.assertFalse(result["success"])
            self.assertIn("error", result)
            self.assertIn("not installed", result["error"])

    def test_run_poll_cycle_without_config_returns_failure(self):
        with tempfile.TemporaryDirectory() as tmp:
            fake = Path(tmp) / "fake_runner.py"
            fake.write_text(FAKE_RUNNER, encoding="utf-8")
            env = {
                "HOMING_PIGEON_RUNNER": str(fake),
                "HOMING_PIGEON_CONFIG": os.path.join(tmp, "missing.json"),
            }
            with mock.patch.dict(os.environ, env):
                result = plugin.tool_run_poll_cycle({})
            self.assertFalse(result["success"])
            self.assertIn("error", result)

    def test_runner_status_when_nothing_installed(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = {
                "HOMING_PIGEON_RUNNER": os.path.join(tmp, "missing-runner"),
                "HOMING_PIGEON_CONFIG": os.path.join(tmp, "missing.json"),
            }
            with mock.patch.dict(os.environ, env):
                result = plugin.tool_runner_status({})
            self.assertFalse(result["installed"])
            self.assertFalse(result["runner_present"])
            self.assertFalse(result["config_present"])
            self.assertIsNone(result["version"])

    def test_invalid_arguments_return_failure_not_exception(self):
        result = plugin.tool_run_poll_cycle({"drain_jobs": 101})
        self.assertFalse(result["success"])
        self.assertIn("error", result)
        result = plugin.tool_run_poll_cycle({"timeout_seconds": 5})
        self.assertFalse(result["success"])


STUB_CANOE_KEY = "canoe-test-key-not-a-real-credential"


class StubBridge:
    """A canned Canoe bridge on loopback, recording what it is sent."""

    def __init__(self):
        import http.server
        import threading

        outer = self
        self.requests = []

        class Handler(http.server.BaseHTTPRequestHandler):
            def log_message(self, *a):
                pass

            def _reply(self, obj, status=200):
                body = json.dumps(obj).encode()
                self.send_response(status)
                self.send_header("Content-Type", "application/json")
                self.send_header("Content-Length", str(len(body)))
                self.end_headers()
                self.wfile.write(body)

            def do_POST(self):
                length = int(self.headers.get("Content-Length") or 0)
                raw = self.rfile.read(length) if length else b""
                outer.requests.append({
                    "method": "POST", "path": self.path,
                    "authorization": self.headers.get("Authorization"),
                    "body": json.loads(raw) if raw else {},
                })
                if self.path == "/dispatch":
                    self._reply({"job_id": "job-123", "state": "queued"}, 202)
                elif self.path == "/oracle":
                    self._reply({"attestation": {"answer": True,
                                                 "sig": "ab" * 48}})
                else:
                    self._reply({"error": "nope"}, 404)

            def do_GET(self):
                outer.requests.append({
                    "method": "GET", "path": self.path,
                    "authorization": self.headers.get("Authorization"),
                    "body": {},
                })
                if self.path == "/jobs/job-123":
                    self._reply({
                        "job_id": "job-123", "state": "done",
                        "verified": True,
                        "view": {"view": "full", "verified": True,
                                 "stdout": "Wed Nov 25 2026\n1795650526\n",
                                 "exit_code": 0},
                    })
                elif self.path == "/jobs":
                    self._reply({"jobs": [{"job_id": "job-123",
                                           "state": "queued"}]})
                else:
                    self._reply({"error": "nope"}, 404)

        self.server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler)
        self.port = self.server.server_address[1]
        self.thread = threading.Thread(target=self.server.serve_forever,
                                       daemon=True)
        self.thread.start()

    @property
    def url(self):
        return "http://127.0.0.1:%d" % self.port

    def stop(self):
        self.server.shutdown()


class DispatchToolsTests(unittest.TestCase):
    def setUp(self):
        self.stub = StubBridge()
        self.addCleanup(self.stub.stop)
        env = {
            "HOMING_PIGEON_BRIDGE_URL": self.stub.url,
            "HOMING_PIGEON_CANOE_KEY": STUB_CANOE_KEY,
        }
        self.env_patch = mock.patch.dict(os.environ, env)
        self.env_patch.start()
        self.addCleanup(self.env_patch.stop)
        plugin._INVOKE_CREDENTIALS = {}
        self.addCleanup(setattr, plugin, "_INVOKE_CREDENTIALS", {})

    def test_dispatch_job_posts_intent_with_credential(self):
        result = plugin.tool_dispatch_job({"kind": "clock"})
        self.assertTrue(result["success"])
        self.assertEqual(result["job_id"], "job-123")
        self.assertEqual(result["state"], "queued")
        sent = self.stub.requests[-1]
        self.assertEqual(sent["path"], "/dispatch")
        self.assertEqual(sent["body"], {"kind": "clock"})
        self.assertEqual(sent["authorization"], "Bearer " + STUB_CANOE_KEY)
        # The credential never rides in a return value.
        self.assertNotIn(STUB_CANOE_KEY, json.dumps(result))

    def test_dispatch_exec_requires_script(self):
        result = plugin.tool_dispatch_job({"kind": "exec"})
        self.assertFalse(result["success"])
        result = plugin.tool_dispatch_job(
            {"kind": "exec", "script": "echo hi", "timeout_sec": 30})
        self.assertTrue(result["success"])
        self.assertEqual(self.stub.requests[-1]["body"],
                         {"kind": "exec", "script": "echo hi",
                          "timeout_sec": 30})

    def test_dispatch_rejects_unknown_kind(self):
        result = plugin.tool_dispatch_job({"kind": "teleport"})
        self.assertFalse(result["success"])

    def test_check_jobs_renders_display_verbatim(self):
        result = plugin.tool_check_jobs({"job_id": "job-123"})
        self.assertTrue(result["success"])
        self.assertEqual(result["state"], "done")
        # The runner's own words, byte for byte, in the display block.
        self.assertEqual(result["_display"],
                         "Wed Nov 25 2026\n1795650526")
        self.assertNotIn(STUB_CANOE_KEY, json.dumps(result))

    def test_check_jobs_list(self):
        result = plugin.tool_check_jobs({})
        self.assertTrue(result["success"])
        self.assertEqual(result["jobs"][0]["state"], "queued")
        self.assertNotIn("_display", result["jobs"][0])

    def test_ask_oracle_passes_attestation_through(self):
        result = plugin.tool_ask_oracle(
            {"job_id": "job-123", "query": "attest:exit_zero"})
        self.assertTrue(result["success"])
        self.assertTrue(result["attestation"]["answer"])
        sent = self.stub.requests[-1]
        self.assertEqual(sent["body"], {"job_id": "job-123",
                                        "query": "attest:exit_zero"})

    def test_missing_credential_is_a_plain_failure(self):
        with mock.patch.dict(os.environ, {}, clear=False):
            os.environ.pop("HOMING_PIGEON_CANOE_KEY", None)
            plugin._INVOKE_CREDENTIALS = {}
            result = plugin.tool_dispatch_job({"kind": "ping"})
        self.assertFalse(result["success"])
        self.assertIn("Canoe credential", result["error"])

    def test_credential_from_invoke_context(self):
        os.environ.pop("HOMING_PIGEON_CANOE_KEY", None)
        resp = plugin.handle_request(rpc(9, "invoke", {
            "tool": "dispatch_job", "arguments": {"kind": "ping"},
            "context": {"credentials":
                        {"HOMING_PIGEON_CANOE_KEY": STUB_CANOE_KEY}},
        }))
        self.assertTrue(resp["result"]["success"])
        self.assertEqual(self.stub.requests[-1]["authorization"],
                         "Bearer " + STUB_CANOE_KEY)

    def test_describe_declares_the_canoe_credential(self):
        resp = plugin.handle_request(rpc(10, "describe"))
        creds = resp["result"]["credentials"]
        self.assertEqual([c["name"] for c in creds],
                         ["HOMING_PIGEON_CANOE_KEY"])
        self.assertTrue(creds[0]["sensitive"])

    def test_no_shared_secret_machinery_in_plugin_source(self):
        source = (
            EXECUTA_DIR / "homing_pigeon_executa" / "plugin.py"
        ).read_text(encoding="utf-8")
        # The signing secret and its machinery never enter the plugin:
        # composing and signing live on the bridge, server side.
        self.assertNotIn("hmac_secret", source)
        self.assertNotIn("sign_payload", source)
        self.assertNotIn("jobcrypto", source)


if __name__ == "__main__":
    unittest.main()
