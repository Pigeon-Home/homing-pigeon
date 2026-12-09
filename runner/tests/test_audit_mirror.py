#!/usr/bin/env python3
"""Audit-log integrity hardening: mirror copy and append-only flag.

The security-gaps inventory named the audit log partial because
there was no append-only flag and no second copy: the hash chain
made an edit show, but only while the counts-file checkpoint
survived, and the chain alone cannot detect tail truncation.

This suite proves the mechanisms that now stand in
runner.guard.security:

- security.audit_mirror_dir names a directory outside the base
  dir; every audit line is appended there as it is written, so
  the mirror holds the full sequence (the primary rolls, the
  mirror does not).
- runner.ops.auditreport.verify_audit_mirror detects an edit,
  a deletion and a tail truncation of the primary against the
  mirror, and detects tampering inside the mirror itself.
- security.audit_append_only asks the writer to apply the OS
  append-only flag (chattr +a on Linux) after each append and
  clear it before a rollover rename; where the platform or
  privilege cannot set it, the write still succeeds.
- Malformed mirror / append-only config is rejected at startup
  validation, and a mirror that resolves to the base dir itself
  is skipped (a copy in the same directory is not a second copy).
"""
import json
import os
import sys
import tempfile
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, REPO)

from runner.guard import security as S  # noqa: E402
from runner.ops import auditreport as AR  # noqa: E402


def _cfg(mirror, **extra):
    sec = {"audit_mirror_dir": mirror}
    sec.update(extra)
    return {"security": sec}


def _write(base, n, cfg=None):
    for i in range(n):
        S.write_audit_entry(base, "policy_env", "denied", "reason-%d" % i,
                            key_id="k1", job_id="j%d" % i, cfg=cfg,
                            mode="enforce")


def _rows(base, name=None):
    path = os.path.join(base, name or S.AUDIT_FILE)
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as fh:
        return [json.loads(line) for line in fh if line.strip()]


def _rewrite(base, rows, name=None):
    path = os.path.join(base, name or S.AUDIT_FILE)
    with open(path, "w", encoding="utf-8") as fh:
        for row in rows:
            fh.write(json.dumps(row) + "\n")


class MirrorWriteTest(unittest.TestCase):
    def test_every_entry_is_mirrored_and_verifies(self):
        with tempfile.TemporaryDirectory() as d:
            base = os.path.join(d, "base")
            mirror = os.path.join(d, "mirror")
            os.makedirs(base)
            _write(base, 3, cfg=_cfg(mirror))
            self.assertEqual(_rows(base), _rows(mirror))
            ok, detail = AR.verify_audit_mirror(base, mirror)
            self.assertTrue(ok, detail)
            self.assertIn("3 mirrored", detail)

    def test_mirror_survives_primary_rollover(self):
        with tempfile.TemporaryDirectory() as d:
            base = os.path.join(d, "base")
            mirror = os.path.join(d, "mirror")
            os.makedirs(base)
            cfg = _cfg(mirror, audit_max_lines=3)
            _write(base, 5, cfg=cfg)
            self.assertEqual([r["seq"] for r in _rows(mirror)],
                             [1, 2, 3, 4, 5])
            ok, detail = AR.verify_audit_mirror(base, mirror)
            self.assertTrue(ok, detail)

    def test_mirror_in_the_base_dir_itself_is_skipped(self):
        with tempfile.TemporaryDirectory() as d:
            _write(d, 2, cfg=_cfg(d))
            # Only the primary log exists; no second copy was made
            # under another name, and the primary still verifies.
            self.assertEqual(sorted(os.listdir(d)),
                             [S.COUNTS_FILE, S.AUDIT_FILE])
            ok, detail = AR.verify_audit_chain(d)
            self.assertTrue(ok, detail)

    def test_no_mirror_configured_writes_no_mirror(self):
        with tempfile.TemporaryDirectory() as d:
            _write(d, 2)
            self.assertEqual(_rows(d)[-1]["seq"], 2)
            ok, detail = AR.verify_audit_mirror(d, os.path.join(d, "nope"))
            self.assertFalse(ok)


class MirrorTamperTest(unittest.TestCase):
    def _setup(self, d):
        base = os.path.join(d, "base")
        mirror = os.path.join(d, "mirror")
        os.makedirs(base)
        _write(base, 4, cfg=_cfg(mirror))
        return base, mirror

    def test_editing_the_primary_is_detected_against_the_mirror(self):
        with tempfile.TemporaryDirectory() as d:
            base, mirror = self._setup(d)
            rows = _rows(base)
            rows[1]["reason"] = "forged"
            _rewrite(base, rows)
            ok, detail = AR.verify_audit_mirror(base, mirror)
            self.assertFalse(ok)
            self.assertIn("seq 2", detail)

    def test_truncating_the_primary_tail_is_detected(self):
        with tempfile.TemporaryDirectory() as d:
            base, mirror = self._setup(d)
            _rewrite(base, _rows(base)[:2])
            # Remove the counts checkpoint too: the chain alone
            # cannot detect this truncation, the mirror can.
            os.remove(os.path.join(base, S.COUNTS_FILE))
            ok, detail = AR.verify_audit_mirror(base, mirror)
            self.assertFalse(ok)
            self.assertIn("mirror", detail)

    def test_deleting_a_primary_record_is_detected(self):
        with tempfile.TemporaryDirectory() as d:
            base, mirror = self._setup(d)
            rows = _rows(base)
            del rows[1]
            _rewrite(base, rows)
            ok, detail = AR.verify_audit_mirror(base, mirror)
            self.assertFalse(ok)

    def test_tampering_inside_the_mirror_is_detected(self):
        with tempfile.TemporaryDirectory() as d:
            base, mirror = self._setup(d)
            rows = _rows(mirror)
            rows[2]["reason"] = "forged"
            _rewrite(mirror, rows)
            ok, detail = AR.verify_audit_mirror(base, mirror)
            self.assertFalse(ok)
            self.assertIn("mirror", detail)


class AppendOnlyTest(unittest.TestCase):
    def test_append_only_config_still_writes_and_rolls(self):
        # Where chattr is unavailable or unprivileged the flag
        # attempt fails silently and the log must keep working,
        # including rollover (which clears the flag first).
        with tempfile.TemporaryDirectory() as d:
            cfg = {"security": {"audit_append_only": True,
                                "audit_max_lines": 3}}
            _write(d, 5, cfg=cfg)
            self.assertEqual([r["seq"] for r in _rows(d)], [4, 5])
            ok, detail = AR.verify_audit_chain(d)
            self.assertTrue(ok, detail)

    def test_set_append_only_flag_never_raises(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "x.jsonl")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write("{}\n")
            result = S.set_append_only_flag(path, True)
            self.assertIsInstance(result, bool)
            self.assertIsInstance(S.set_append_only_flag(path, False), bool)
            self.assertFalse(S.set_append_only_flag(
                os.path.join(d, "missing"), True))


class MirrorConfigTest(unittest.TestCase):
    def test_valid_config_passes_validation(self):
        S.validate_security_config(
            {"security": {"audit_mirror_dir": "/somewhere/else",
                          "audit_append_only": True}})

    def test_bad_mirror_dir_is_rejected(self):
        for bad in ("", 7, "bad\nname"):
            with self.assertRaises(RuntimeError):
                S.validate_security_config(
                    {"security": {"audit_mirror_dir": bad}})

    def test_bad_append_only_is_rejected(self):
        with self.assertRaises(RuntimeError):
            S.validate_security_config(
                {"security": {"audit_append_only": "yes"}})

    def test_helpers_read_the_config(self):
        cfg = _cfg("/somewhere/else", audit_append_only=True)
        self.assertEqual(S.audit_mirror_dir(cfg), "/somewhere/else")
        self.assertTrue(S.audit_append_only(cfg))
        self.assertIsNone(S.audit_mirror_dir({}))
        self.assertFalse(S.audit_append_only({}))


if __name__ == "__main__":
    unittest.main(verbosity=2)
