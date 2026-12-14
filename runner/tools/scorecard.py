"""The Homing Pigeon scorecard writer.

Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026

The design this tool implements is written in
docs/infrastructure-documents/project/scorecard-design-2026-12-03.md,
which records Argon's peer review design of 3 December 2026 and the
supposition the first seeding was measured against.

The shape, in brief. At the close of a research cycle the cycle owner
measures the six ledger metrics from the records that cycle touched and
hands them to this writer as an inputs file. The writer validates the
inputs, refuses what the design bans, computes the two epochs and the
header, and renders the machine record (scorecard.json) and the plain
English digest (scorecard.md) that stand beside statistics.md in
docs/infrastructure-documents/project/. The writer measures nothing
itself: the cycle measures, the writer keeps the shape honest.

The rules the writer enforces, each one from the design:

- No single headline number. The card carries the Three Brags, a three
  line summary backed by a six metric ledger across three pillars:
  what the system is doing, what it is not doing, and how cheap it is.
- Two epochs. The Foundational Epoch runs from 2026-10-11. The High
  Frequency Epoch runs from 2026-12-03, Cycle 1.
- Banned metrics are refused wherever they appear in the inputs:
  lines of code, commit counts, and any percentage toward a P versus
  NP solution. A banned key stops the run.
- A discrepancy is shown as the conflict itself. Its figures stand
  side by side, never averaged, and an inputs file that offers a
  single figure or an average for a discrepancy is refused.
- The header is computed, never supplied. A red SPANK in the ledger,
  or a discrepancy unreconciled for more than 6 cycles, makes the
  header FRICTION. FRICTION reads STEADY only when an Argon peer
  review sign off stands in the inputs. An inputs file that asks for
  STEADY against the computed FRICTION, with no sign off, is refused.
- A metric the cycle could not trace to a record is carried as null
  and rendered as unmeasured. The writer never estimates.
- The two outputs are standing records, so they are replaced whole
  or not at all, through the project's one atomic writer
  (runner/guard/atomicio.py): a crash or a power cut mid-write
  leaves the previous card standing, never a truncated one. The
  pattern is the one claybabe's geode.py uses for its training plan
  and progress files (temp file, then os.replace), carried here
  2026-12-14 by the geode review.

Usage:
    python3 runner/tools/scorecard.py check --inputs INPUTS.json
    python3 runner/tools/scorecard.py write --inputs INPUTS.json \
        --json-out scorecard.json --md-out scorecard.md
"""

import argparse
import datetime
import json
import os
import sys

AGENT_STAMP = "00000000-muse-7e57-d0c5-58316a922026"

FOUNDATIONAL_START = datetime.date(2026, 10, 11)
HIGH_FREQUENCY_START = datetime.date(2026, 12, 3)
DISCREPANCY_FRICTION_CYCLES = 6

# Keys the design bans from the card, in normalized form (lowercase,
# underscores removed). The scan walks the whole inputs tree, so a
# banned metric cannot ride in under a pillar or a nested record.
BANNED_KEYS = {
    "linesofcode",
    "loc",
    "commitcount",
    "commitcounts",
    "commits",
    "commitscount",
    "percenttopversusnp",
    "percenttopnpsolution",
    "pnpsolutionpercent",
    "progresstosolutionpercent",
}

LEDGER_KEYS = (
    "cycles_run",
    "release_train",
    "claims_reviewed",
    "active_obstructions",
    "spank_ledger_24h",
    "cost",
)


class ScorecardError(Exception):
    """An inputs file the writer refuses, with the reason."""


def _norm_key(key):
    return str(key).lower().replace("_", "").replace(" ", "")


def _scan_banned(node, path="inputs"):
    if isinstance(node, dict):
        for key, value in node.items():
            if _norm_key(key) in BANNED_KEYS:
                raise ScorecardError(
                    "banned metric refused at %s: %r is on the banned "
                    "list (lines of code, commit counts, and any "
                    "percentage toward a P versus NP solution never "
                    "stand on the card)" % (path, key)
                )
            _scan_banned(value, "%s.%s" % (path, key))
    elif isinstance(node, list):
        for index, value in enumerate(node):
            _scan_banned(value, "%s[%d]" % (path, index))


def _require(mapping, key, where):
    if not isinstance(mapping, dict) or key not in mapping:
        raise ScorecardError("inputs are missing %s.%s" % (where, key))
    return mapping[key]


def _validate_discrepancies(discrepancies):
    if not isinstance(discrepancies, list):
        raise ScorecardError("not_doing.discrepancies must be a list")
    for entry in discrepancies:
        if not isinstance(entry, dict):
            raise ScorecardError("each discrepancy must be an object")
        if "value" in entry or "average" in entry or "mean" in entry:
            raise ScorecardError(
                "discrepancy %r offers a single or averaged figure; "
                "the card shows the conflict itself, every figure "
                "standing, never an average"
                % (entry.get("name", "<unnamed>"),)
            )
        values = _require(entry, "values", "discrepancy")
        if not isinstance(values, list) or len(values) < 2:
            raise ScorecardError(
                "discrepancy %r must carry at least two standing "
                "figures" % (entry.get("name", "<unnamed>"),)
            )
        if len(set(values)) != len(values):
            raise ScorecardError(
                "discrepancy %r carries the same figure twice; a "
                "conflict needs two different figures"
                % (entry.get("name", "<unnamed>"),)
            )
        cycles = _require(entry, "cycles_unreconciled", "discrepancy")
        if cycles is not None and (not isinstance(cycles, int) or cycles < 0):
            raise ScorecardError(
                "discrepancy %r has an invalid cycles_unreconciled"
                % (entry.get("name", "<unnamed>"),)
            )


def validate_inputs(inputs):
    """Validate the inputs tree against the design. Returns inputs."""
    if not isinstance(inputs, dict):
        raise ScorecardError("inputs must be a JSON object")
    _scan_banned(inputs)
    cycle = _require(inputs, "cycle", "inputs")
    _require(cycle, "number", "cycle")
    closed = _require(cycle, "closed_on", "cycle")
    try:
        closed_date = datetime.date.fromisoformat(str(closed))
    except ValueError:
        raise ScorecardError("cycle.closed_on is not a date: %r" % (closed,))
    if closed_date < HIGH_FREQUENCY_START:
        raise ScorecardError(
            "cycle.closed_on %s predates the High Frequency Epoch "
            "start %s" % (closed_date, HIGH_FREQUENCY_START)
        )
    for pillar in ("doing", "not_doing", "cheap"):
        _require(inputs, pillar, "inputs")
    _validate_discrepancies(inputs["not_doing"].get("discrepancies", []))
    return inputs


def compute_epochs(closed_on):
    """The two epoch counters for a closing date, as plain counts."""
    closed_date = datetime.date.fromisoformat(str(closed_on))
    return {
        "foundational": {
            "start": FOUNDATIONAL_START.isoformat(),
            "days_elapsed": (closed_date - FOUNDATIONAL_START).days,
        },
        "high_frequency": {
            "start": HIGH_FREQUENCY_START.isoformat(),
            "day": (closed_date - HIGH_FREQUENCY_START).days + 1,
        },
    }


def friction_reasons(inputs):
    """Why the header must read FRICTION, or an empty list."""
    reasons = []
    ledger = inputs["not_doing"].get("spank_ledger_24h") or {}
    if ledger.get("red_spank"):
        reasons.append("a red SPANK stands in the 24 hour SPANK ledger")
    for entry in inputs["not_doing"].get("discrepancies", []):
        cycles = entry.get("cycles_unreconciled")
        if cycles is not None and cycles > DISCREPANCY_FRICTION_CYCLES:
            reasons.append(
                "the %s discrepancy has stood unreconciled for %s "
                "cycles, past the %s cycle limit"
                % (entry.get("name", "unnamed"), cycles,
                   DISCREPANCY_FRICTION_CYCLES)
            )
    return reasons


def compute_header(inputs):
    """STEADY or FRICTION, computed from the ledger and the sign off.

    A requested STEADY that contradicts the computed FRICTION, with no
    Argon sign off in the inputs, is a refusal, not a quiet override:
    the cycle must either record the sign off or publish the FRICTION.
    """
    reasons = friction_reasons(inputs)
    signoff = inputs.get("argon_signoff")
    if reasons and signoff:
        return "STEADY", reasons, True
    if reasons:
        requested = inputs.get("requested_header")
        if requested == "STEADY":
            raise ScorecardError(
                "the inputs ask for a STEADY header while the ledger "
                "computes FRICTION (%s), and no Argon peer review "
                "sign off stands in the inputs to clear it"
                % "; ".join(reasons)
            )
        return "FRICTION", reasons, False
    return "STEADY", [], False


def _fmt_usd(value):
    if value is None:
        return "unmeasured"
    if float(value) == int(float(value)):
        return "%d dollars" % int(float(value))
    return "about %d dollars" % int(round(float(value)))


def _discrepancy_text(entry):
    figures = " against ".join(str(v) for v in entry["values"])
    unit = entry.get("unit", "")
    delta = None
    if all(isinstance(v, (int, float)) for v in entry["values"]):
        delta = round(max(entry["values"]) - min(entry["values"]), 1)
    text = "%s: %s%s, UNRECONCILED" % (entry.get("name", "unnamed"),
                                       figures,
                                       (" " + unit) if unit else "")
    if delta is not None:
        text += " (a %s %s split)" % (delta, unit)
    return text


def render_brags(card):
    """The Three Brags, rendered from the card's own figures."""
    doing = card["ledger"]["cycles_run"]
    train = card["ledger"]["release_train"]
    spank = card["ledger"]["spank_ledger_24h"]
    premise = card["not_doing_premise"]
    cost = card["ledger"]["cost"]

    if doing.get("total") is not None:
        cycles_text = "%s research cycles stand landed" % doing["total"]
    else:
        cycles_text = "the research cycle count stands unmeasured"
    if train.get("latest_shipped"):
        train_text = ("the release train has shipped %s as a verified "
                      "release with %s assets, as of %s"
                      % (train["latest_shipped"], train.get("assets"),
                         card["closed_on"]))
    else:
        train_text = "the release train position stands unmeasured"
    brag1 = ("The system runs a full research, test, and peer review "
             "cycle every 30 minutes across five AI seats: %s, and %s."
             % (cycles_text, train_text))

    if spank.get("entries") is not None:
        spank_text = ("the build watch logged %s failure entries in "
                      "the last day, %s of them a red SPANK, with %s "
                      "unresolved"
                      % (spank["entries"],
                         "one" if spank.get("red_spank") else "none",
                         spank.get("unresolved")))
    else:
        spank_text = "the SPANK ledger stands unmeasured"
    conflict_text = ""
    if card["discrepancies"]:
        conflict_text = ("; " + "; ".join(
            _discrepancy_text(e) for e in card["discrepancies"]))
    brag2 = ("It is not faking results: %s, and the P versus NP "
             "premise stands at %s with %s%s."
             % (spank_text, premise.get("status", "UNKNOWN"),
                ", ".join(premise.get("obstructions", [])) or "no "
                "obstruction named", conflict_text))

    brag3 = ("The whole lab runs on pocket change: %s of GPU time "
             "spent from a prepaid pool of %s, and fixed infrastructure "
             "capped at %s a month."
             % (_fmt_usd(cost.get("gpu_spent_usd")),
                _fmt_usd(cost.get("gpu_pool_usd")),
                _fmt_usd(cost.get("fixed_infra_monthly_cap_usd"))))
    return [brag1, brag2, brag3]


def build_card(inputs):
    """Validate inputs and build the full scorecard record."""
    validate_inputs(inputs)
    header, reasons, cleared = compute_header(inputs)
    doing = inputs["doing"]
    not_doing = inputs["not_doing"]
    cheap = inputs["cheap"]
    sources = inputs.get("sources", {})
    card = {
        "stamp": AGENT_STAMP,
        "cycle": inputs["cycle"]["number"],
        "closed_on": inputs["cycle"]["closed_on"],
        "header": header,
        "friction_reasons": reasons,
        "friction_cleared_by_signoff": cleared,
        "epochs": compute_epochs(inputs["cycle"]["closed_on"]),
        "ledger": {
            "cycles_run": {
                "total": doing.get("cycles_run_total"),
                "today": doing.get("cycles_run_today"),
                "source": sources.get("cycles_run"),
            },
            "release_train": {
                "latest_shipped": (doing.get("release_train") or {}).get(
                    "latest_shipped"),
                "assets": (doing.get("release_train") or {}).get("assets"),
                "in_flight": (doing.get("release_train") or {}).get(
                    "in_flight"),
                "burnt": (doing.get("release_train") or {}).get(
                    "burnt", []),
                "source": sources.get("release_train"),
            },
            "claims_reviewed": {
                "reviewed": (doing.get("claims") or {}).get("reviewed"),
                "with_open_obstructions": (doing.get("claims") or {}).get(
                    "with_open_obstructions"),
                "source": sources.get("claims"),
            },
            "active_obstructions": {
                "count": not_doing.get("active_obstructions"),
                "source": sources.get("active_obstructions"),
            },
            "spank_ledger_24h": {
                "entries": (not_doing.get("spank_ledger_24h") or {}).get(
                    "entries"),
                "failed_runs_dated_today": (
                    not_doing.get("spank_ledger_24h") or {}).get(
                    "failed_runs_dated_today"),
                "red_spank": bool(
                    (not_doing.get("spank_ledger_24h") or {}).get(
                        "red_spank")),
                "unresolved": (not_doing.get("spank_ledger_24h") or {}).get(
                    "unresolved"),
                "source": sources.get("spank_ledger_24h"),
            },
            "cost": {
                "gpu_pool_usd": cheap.get("gpu_pool_usd"),
                "gpu_spent_usd": cheap.get("gpu_spent_usd"),
                "fixed_infra_monthly_cap_usd": cheap.get(
                    "fixed_infra_monthly_cap_usd"),
                "cost_per_cycle_usd": cheap.get("cost_per_cycle_usd"),
                "source": sources.get("cost"),
            },
        },
        "not_doing_premise": not_doing.get("premise", {}),
        "relay": doing.get("relay", {}),
        "discrepancies": not_doing.get("discrepancies", []),
        "argon_signoff": inputs.get("argon_signoff"),
    }
    card["brags"] = render_brags(card)
    return card


def _metric_line(name, value, source):
    rendered = "unmeasured" if value is None else str(value)
    line = "- %s: %s" % (name, rendered)
    if source:
        line += " (source: %s)" % source
    return line


def render_digest(card):
    """The plain English digest page, in the project's document form."""
    lines = []
    lines.append("# The Homing Pigeon scorecard")
    lines.append("")
    lines.append("Cycle %s, closed %s. Header: %s."
                 % (card["cycle"], card["closed_on"], card["header"]))
    for reason in card["friction_reasons"]:
        lines.append("Friction: %s." % reason)
    if card["friction_cleared_by_signoff"]:
        lines.append("The header reads STEADY under an Argon peer "
                     "review sign off recorded in the inputs.")
    lines.append("")
    lines.append("The design, and the supposition the first seeding "
                 "was measured against, stand in the design note "
                 "(scorecard-design-2026-12-03.md in this drawer). "
                 "The machine record is scorecard.json beside this "
                 "page. The writer is runner/tools/scorecard.py.")
    lines.append("")
    lines.append("## The epochs")
    lines.append("")
    lines.append("- Foundational Epoch: from %s, %s days elapsed."
                 % (card["epochs"]["foundational"]["start"],
                    card["epochs"]["foundational"]["days_elapsed"]))
    lines.append("- High Frequency Epoch: from %s, day %s."
                 % (card["epochs"]["high_frequency"]["start"],
                    card["epochs"]["high_frequency"]["day"]))
    lines.append("")
    lines.append("## What it is doing")
    lines.append("")
    ledger = card["ledger"]
    lines.append(_metric_line("Research cycles landed",
                              ledger["cycles_run"]["total"],
                              ledger["cycles_run"]["source"]))
    lines.append(_metric_line("Research cycles landed today",
                              ledger["cycles_run"]["today"],
                              ledger["cycles_run"]["source"]))
    train = ledger["release_train"]
    train_value = None
    if train["latest_shipped"]:
        train_value = "%s shipped, %s assets, %s in flight, as of %s" % (
            train["latest_shipped"], train["assets"], train["in_flight"],
            card["closed_on"])
    lines.append(_metric_line("Release train", train_value,
                              train["source"]))
    claims = ledger["claims_reviewed"]
    claims_value = None
    if claims["reviewed"] is not None:
        claims_value = "%s reviewed, %s carrying open obstructions" % (
            claims["reviewed"], claims["with_open_obstructions"])
    lines.append(_metric_line("Claims reviewed", claims_value,
                              claims["source"]))
    relay = card["relay"]
    if relay:
        lines.append(_metric_line(
            "Seat relay", "%s seats, %s" % (relay.get("seats"),
                                             relay.get("state")),
            None))
    lines.append("")
    lines.append("## What it is not doing")
    lines.append("")
    lines.append(_metric_line("Active obstructions",
                              ledger["active_obstructions"]["count"],
                              ledger["active_obstructions"]["source"]))
    spank = ledger["spank_ledger_24h"]
    spank_value = None
    if spank["entries"] is not None:
        spank_value = ("%s entries logged, %s failed runs dated today, "
                       "red SPANK %s, %s unresolved"
                       % (spank["entries"],
                          spank["failed_runs_dated_today"],
                          "yes" if spank["red_spank"] else "no",
                          spank["unresolved"]))
    lines.append(_metric_line("SPANK ledger, 24 hours", spank_value,
                              spank["source"]))
    premise = card["not_doing_premise"]
    lines.append(_metric_line(
        "P versus NP premise",
        "%s (%s)" % (premise.get("status"),
                     ", ".join(premise.get("obstructions", []))),
        None))
    for entry in card["discrepancies"]:
        lines.append("- Discrepancy standing open: %s."
                     % _discrepancy_text(entry))
    for burnt in train["burnt"]:
        lines.append("- Burnt release number, kept as a scar: %s."
                     % burnt)
    lines.append("")
    lines.append("## How cheap it is")
    lines.append("")
    cost = ledger["cost"]
    lines.append(_metric_line("GPU pool", _fmt_usd(cost["gpu_pool_usd"]),
                              cost["source"]))
    lines.append(_metric_line("GPU spent", _fmt_usd(cost["gpu_spent_usd"]),
                              cost["source"]))
    lines.append(_metric_line("Fixed infrastructure cap, monthly",
                              _fmt_usd(cost["fixed_infra_monthly_cap_usd"]),
                              cost["source"]))
    lines.append(_metric_line("Cost per cycle",
                              _fmt_usd(cost["cost_per_cycle_usd"]),
                              cost["source"]))
    lines.append("")
    lines.append("## The Three Brags")
    lines.append("")
    for brag in card["brags"]:
        lines.append("- %s" % brag)
    lines.append("")
    return "\n".join(lines)


def _load_atomicio():
    """runner/guard/atomicio.py, whichever way this file is running.

    Loaded by path, relative to this file, so the package import
    never runs runner/__init__.py for a tool that only needs the
    one writer; the package route stands as the fallback. Loaded
    lazily: `check` and this module's importers never pay for it,
    and a tree missing the writer fails the write loudly rather
    than falling back to a truncating write.
    """
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, os.pardir, "guard", "atomicio.py")
    if os.path.isfile(path):
        import importlib.util
        spec = importlib.util.spec_from_file_location("hp_atomicio",
                                                       path)
        if spec is not None and spec.loader is not None:
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            return mod
    from runner.guard import atomicio
    return atomicio


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("check", "write"):
        p = sub.add_parser(name)
        p.add_argument("--inputs", required=True)
        if name == "write":
            p.add_argument("--json-out", required=True)
            p.add_argument("--md-out", required=True)
    args = parser.parse_args(argv)
    with open(args.inputs, "r", encoding="utf-8") as handle:
        inputs = json.load(handle)
    try:
        card = build_card(inputs)
    except ScorecardError as error:
        print("scorecard refused: %s" % error, file=sys.stderr)
        return 2
    if args.command == "write":
        atomicio = _load_atomicio()
        # Mode 0o644, not atomicio's 0o600 state-file default: the
        # card and its digest are published records other readers
        # open, the mode the plain writes they replace produced.
        atomicio.write_json(args.json_out, card, mode=0o644,
                            indent=2, sort_keys=False, newline=True)
        atomicio.write_text(args.md_out, render_digest(card),
                            mode=0o644)
    print("scorecard %s: cycle %s header %s"
          % (args.command, card["cycle"], card["header"]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
