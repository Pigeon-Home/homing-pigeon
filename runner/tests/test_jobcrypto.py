#!/usr/bin/env python3
"""Per-job encryption (runner/wire/jobcrypto.py): RFC vectors first.

The construction is only worth anything if the primitives are the
standard ones, so this file pins AES-256, GCM, the AEAD
composition, and HKDF against published test data before it tests
a single envelope. Envelope tests then pin the wire discipline:
sign the envelope as transmitted, verify before decrypting, and
let no malformed shape reach a plaintext.
"""

import hashlib
import json
import os
import sys
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, REPO)
sys.path.insert(0, os.path.join(REPO, "runner", "cloud"))

from runner.wire import jobcrypto  # noqa: E402
from runner.wire.jobcrypto import JobCryptoError  # noqa: E402
from runner.runner import sign_payload, verify_body_keyed  # noqa: E402

SECRET = ("kX9f" "2vQz" "7Lp4" "Wd8s" "Rb3N" "j6Hc" "5Ty1" "Mx0G" "aVqP")
OTHER_SECRET = ("Zp8w" "Qx3K" "v7Nm" "2Bs9" "Df4G" "h6Jk" "1Lc5" "Rt0V" "yUnB")
SUNSCREEN = (b"Ladies and Gentlemen of the class of '99: If I could "
             b"offer you only one tip for the future, sunscreen "
             b"would be it.")


def _sign(payload, secret):
    return sign_payload(payload, secret)


class AesBlockVectorTest(unittest.TestCase):
    def test_fips197_aes256_block(self):
        # FIPS 197 C.3: AES-256 encrypt
        key = bytes.fromhex(
            "000102030405060708090a0b0c0d0e0f"
            "101112131415161718191a1b1c1d1e1f")
        pt = bytes.fromhex("00112233445566778899aabbccddeeff")
        rk = jobcrypto._aes256_expand(key)
        ct = jobcrypto._aes_encrypt_block(pt, rk)
        self.assertEqual(ct.hex(), "8ea2b7ca516745bfeafc49904b496089")


class AeadVectorTest(unittest.TestCase):
    # NIST SP 800-38D style vector (AES-256-GCM, 12-byte nonce)
    KEY = bytes.fromhex(
        "000102030405060708090a0b0c0d0e0f"
        "101112131415161718191a1b1c1d1e1f")
    NONCE = bytes(12)
    PT = bytes.fromhex("000102030405060708090a0b0c0d0e0f")

    def test_aes256_gcm_known_vector(self):
        out = jobcrypto.aead_encrypt(self.KEY, self.NONCE, self.PT, b"")
        ct, tag = out[:-16], out[-16:]
        self.assertEqual(ct.hex(), "0ebdb7ddb12985ba00a1a33e14219f96")
        self.assertEqual(tag.hex(), "2a62b8712eb3268f46c04c1e4bd0ed40")
        self.assertEqual(
            jobcrypto.aead_decrypt(self.KEY, self.NONCE, out, b""),
            self.PT)

    def test_roundtrip_with_aad(self):
        aad = b"job-id\x00key-id\x00aes-256-gcm/hkdf-sha384"
        out = jobcrypto.aead_encrypt(self.KEY, self.NONCE, self.PT, aad)
        self.assertEqual(
            jobcrypto.aead_decrypt(self.KEY, self.NONCE, out, aad),
            self.PT)

    def test_tag_tamper_rejected(self):
        out = bytearray(jobcrypto.aead_encrypt(
            self.KEY, self.NONCE, self.PT, b"aad"))
        out[-1] ^= 0x01
        with self.assertRaises(JobCryptoError):
            jobcrypto.aead_decrypt(self.KEY, self.NONCE,
                                   bytes(out), b"aad")

    def test_ciphertext_tamper_rejected(self):
        out = bytearray(jobcrypto.aead_encrypt(
            self.KEY, self.NONCE, self.PT, b"aad"))
        out[0] ^= 0x01
        with self.assertRaises(JobCryptoError):
            jobcrypto.aead_decrypt(self.KEY, self.NONCE,
                                   bytes(out), b"aad")

    def test_wrong_aad_rejected(self):
        out = jobcrypto.aead_encrypt(self.KEY, self.NONCE,
                                     self.PT, b"aad")
        with self.assertRaises(JobCryptoError):
            jobcrypto.aead_decrypt(self.KEY, self.NONCE, out,
                                   b"different aad")

    def test_short_input_rejected(self):
        with self.assertRaises(JobCryptoError):
            jobcrypto.aead_decrypt(self.KEY, self.NONCE,
                                   b"\x00" * 8, b"aad")


class AeadBulkXorEquivalenceTest(unittest.TestCase):
    """aead_decrypt XORs each chunk as one integer instead of
    byte-at-a-time. These tests pin that the bulk form is
    semantically identical to the old loop: round-trips at
    empty, short, chunk-boundary and large sizes, bodies with
    leading zero octets (which a careless integer conversion
    would drop), and a direct comparison against a reference
    byte-at-a-time CTR decrypt built from the same internals."""

    KEY = bytes.fromhex(
        "000102030405060708090a0b0c0d0e0f"
        "101112131415161718191a1b1c1d1e1f")
    NONCE = bytes(range(12))
    AAD = b"job-id\x00key-id\x00aes-256-gcm/hkdf-sha384"

    @staticmethod
    def _body(n, seed=b"bulk-xor"):
        return hashlib.shake_256(seed).digest(n)

    @staticmethod
    def _reference_decrypt(key, nonce, ct_and_tag, aad):
        # The pre-fix algorithm, byte-at-a-time, tag check aside:
        # recompute the CTR keystream and XOR octet by octet.
        ct = ct_and_tag[:-16]
        rk = jobcrypto._aes256_expand(key)
        j0 = nonce + b"\x00\x00\x00\x01"
        counter = jobcrypto._inc32(j0)
        pt = bytearray()
        for off in range(0, len(ct), 16):
            ks = jobcrypto._aes_encrypt_block(counter, rk)
            chunk = ct[off:off + 16]
            pt.extend(a ^ b for a, b in zip(chunk, ks))
            counter = jobcrypto._inc32(counter)
        return bytes(pt)

    def test_roundtrip_empty_and_short_bodies(self):
        for n in (0, 1, 2, 15):
            with self.subTest(n=n):
                pt = self._body(n, seed=b"short-%d" % n)
                out = jobcrypto.aead_encrypt(self.KEY, self.NONCE,
                                             pt, self.AAD)
                self.assertEqual(
                    jobcrypto.aead_decrypt(self.KEY, self.NONCE,
                                           out, self.AAD), pt)

    def test_roundtrip_chunk_boundary_sizes(self):
        for n in (16, 17, 31, 32, 33, 47, 48, 49, 64, 100):
            with self.subTest(n=n):
                pt = self._body(n, seed=b"edge-%d" % n)
                out = jobcrypto.aead_encrypt(self.KEY, self.NONCE,
                                             pt, self.AAD)
                self.assertEqual(
                    jobcrypto.aead_decrypt(self.KEY, self.NONCE,
                                           out, self.AAD), pt)

    def test_roundtrip_large_body(self):
        pt = self._body(131072 + 7)
        out = jobcrypto.aead_encrypt(self.KEY, self.NONCE, pt, self.AAD)
        self.assertEqual(
            jobcrypto.aead_decrypt(self.KEY, self.NONCE, out, self.AAD),
            pt)

    def test_leading_zero_octets_survive(self):
        for pt in (b"\x00" * 64,
                   b"\x00" * 17 + self._body(45, seed=b"tail"),
                   b"\x00" + self._body(15, seed=b"one-zero"),
                   b"\xff" * 33,
                   bytes(16) + b"\x00" * 16):
            with self.subTest(head=pt[:4].hex(), n=len(pt)):
                out = jobcrypto.aead_encrypt(self.KEY, self.NONCE,
                                             pt, self.AAD)
                got = jobcrypto.aead_decrypt(self.KEY, self.NONCE,
                                             out, self.AAD)
                self.assertEqual(got, pt)
                self.assertEqual(len(got), len(pt))

    def test_decrypt_matches_byte_at_a_time_reference(self):
        for n in (0, 1, 16, 17, 63, 4096, 65537):
            with self.subTest(n=n):
                pt = self._body(n, seed=b"ref-%d" % n)
                out = jobcrypto.aead_encrypt(self.KEY, self.NONCE,
                                             pt, self.AAD)
                self.assertEqual(
                    jobcrypto.aead_decrypt(self.KEY, self.NONCE,
                                           out, self.AAD),
                    self._reference_decrypt(self.KEY, self.NONCE,
                                            out, self.AAD))


class HkdfVectorTest(unittest.TestCase):
    def test_rfc5869_test_case_1_sha256(self):
        # RFC 5869 publishes SHA-256/SHA-1 cases; this one pins
        # the extract-and-expand structure both hashes share.
        okm = jobcrypto.hkdf(b"\x0b" * 22, bytes(range(13)),
                             bytes(range(0xF0, 0xFA)), 42,
                             hashfn=hashlib.sha256)
        self.assertEqual(
            okm.hex(),
            "3cb25f25faacd57a90434f64d0362f2a"
            "2d2d0a90cf1a5a4c5db02d56ecc4c5bf"
            "34007208d5b887185865")

    def test_hkdf_sha384_pin(self):
        # RFC 5869 has no SHA-384 case. This value was generated
        # by this implementation AFTER the SHA-256 case above
        # validated the shared code path; it pins the production
        # hash choice against drift, and is labeled a pin, not a
        # published vector.
        okm = jobcrypto.hkdf(b"\x0b" * 22, bytes(range(13)),
                             bytes(range(0xF0, 0xFA)), 42)
        self.assertEqual(
            okm.hex(),
            "9b5097a86038b805309076a44b3a9f38"
            "063e25b516dcbf369f394cfab43685f7"
            "48b6457763e4f0204fc5")


SIGNED_JOB = None  # built in setUpModule from a real payload


def _signed_job(job_id="job-1", secret=SECRET, **kw):
    payload = {"v": 1, "type": "job", "job_id": job_id,
               "issued_at": "2026-10-19T00:00:00Z", "kind": "ping"}
    payload.update(kw)
    return sign_payload(payload, secret)


class DecryptBodyDefectsTest(unittest.TestCase):
    """Queue A refill: decrypt_body's last two defect
    legs (coverage run 40189711740: lines 344,
    349-350). The function's contract: any defect in
    a verified envelope raises JobCryptoError -- a
    ciphertext shorter than its own tag, and a
    plaintext that decrypts (under the right key and
    AAD) to bytes that are not UTF-8.
    """

    def test_a_ciphertext_shorter_than_its_tag(self):
        import base64
        wire = jobcrypto.encrypt_body(_signed_job(), SECRET,
                                      "job-1", "", _sign)
        payload, _kid = verify_body_keyed(wire, {"": SECRET})
        enc = payload["hp_enc"]
        ct = base64.b64decode(enc["ct"])
        enc["ct"] = base64.b64encode(ct[:8]).decode("ascii")
        with self.assertRaisesRegex(JobCryptoError,
                                    "shorter than its tag"):
            jobcrypto.decrypt_body(payload, SECRET, "job-1", "")

    def test_a_non_utf8_plaintext(self):
        import base64
        nonce = bytes(range(12))
        key = jobcrypto._job_key(SECRET, nonce)
        ct = jobcrypto.aead_encrypt(
            key, nonce, b"\xff\xfe not utf-8",
            jobcrypto._aad("job-1", ""))
        payload = {"hp_enc": {
            "alg": jobcrypto.ALG,
            "nonce": base64.b64encode(nonce).decode("ascii"),
            "ct": base64.b64encode(ct).decode("ascii")}}
        with self.assertRaisesRegex(JobCryptoError, "not UTF-8"):
            jobcrypto.decrypt_body(payload, SECRET, "job-1", "")


class EnvelopeTest(unittest.TestCase):
    def test_roundtrip_through_real_verification(self):
        body = _signed_job()
        wire = jobcrypto.encrypt_body(body, SECRET, "job-1", "",
                                      _sign)
        payload, key_id = verify_body_keyed(wire, {"": SECRET})
        self.assertEqual(key_id, "")
        self.assertTrue(jobcrypto.is_envelope(payload))
        self.assertEqual(set(payload["hp_enc"]),
                         {"alg", "nonce", "ct"})
        back = jobcrypto.decrypt_body(payload, SECRET, "job-1", "")
        self.assertEqual(back, body)
        job, key_id2 = verify_body_keyed(back, {"": SECRET})
        self.assertEqual(job["job_id"], "job-1")
        self.assertEqual(key_id2, "")

    def test_envelope_shape_is_exact(self):
        wire = jobcrypto.encrypt_body(_signed_job(), SECRET,
                                      "job-1", "", _sign)
        env = json.loads(wire[:wire.rfind(',"sig":"')] + "}")
        self.assertEqual(env["hp_enc"]["alg"],
                         "aes-256-gcm/hkdf-sha384")
        import base64
        self.assertEqual(len(base64.b64decode(env["hp_enc"]["nonce"])),
                         12)

    def test_nonce_uniqueness(self):
        body = _signed_job()
        nonces = set()
        for _ in range(64):
            wire = jobcrypto.encrypt_body(body, SECRET, "job-1", "",
                                          _sign)
            env = json.loads(wire[:wire.rfind(',"sig":"')] + "}")
            nonces.add(env["hp_enc"]["nonce"])
        self.assertEqual(len(nonces), 64)

    def test_wrong_secret_rejected(self):
        wire = jobcrypto.encrypt_body(_signed_job(), SECRET,
                                      "job-1", "", _sign)
        payload, _ = verify_body_keyed(wire, {"": SECRET})
        with self.assertRaises(JobCryptoError):
            jobcrypto.decrypt_body(payload, OTHER_SECRET,
                                   "job-1", "")

    def test_wrong_job_id_rejected(self):
        # The AAD binds the envelope to its job_id: replaying the
        # same envelope under another id must not decrypt.
        wire = jobcrypto.encrypt_body(_signed_job(), SECRET,
                                      "job-1", "", _sign)
        payload, _ = verify_body_keyed(wire, {"": SECRET})
        with self.assertRaises(JobCryptoError):
            jobcrypto.decrypt_body(payload, SECRET, "job-2", "")

    def test_key_id_selects_its_secret(self):
        secrets = {"": SECRET, "alt": OTHER_SECRET}
        body = _signed_job(secret=OTHER_SECRET, key_id="alt")
        wire = jobcrypto.encrypt_body(body, OTHER_SECRET, "job-1",
                                      "alt", _sign)
        payload, key_id = verify_body_keyed(wire, secrets)
        self.assertEqual(key_id, "alt")
        back = jobcrypto.decrypt_body(payload, OTHER_SECRET,
                                      "job-1", "alt")
        self.assertEqual(back, body)
        with self.assertRaises(JobCryptoError):
            jobcrypto.decrypt_body(payload, SECRET, "job-1", "alt")

    MALFORMED = [
        ("missing hp_enc", {}),
        ("hp_enc not an object", {"hp_enc": "x"}),
        ("extra member", {"hp_enc": {"alg": jobcrypto.ALG,
                                     "nonce": "AAAA", "ct": "AAAA"},
                          "surprise": 1}),
        ("unknown alg", {"hp_enc": {"alg": "aes-gcm",
                                    "nonce": "AAAAAAAAAAAAAAA=",
                                    "ct": "AAAAAAAAAAAAAAAAAAAAAA=="}}),
        ("nonce missing", {"hp_enc": {"alg": jobcrypto.ALG,
                                      "ct": "AAAAAAAAAAAAAAAAAAAAAA=="}}),
        ("nonce bad base64", {"hp_enc": {"alg": jobcrypto.ALG,
                                         "nonce": "!!!",
                                         "ct": "AAAAAAAAAAAAAAAAAAAAAA=="}}),
        ("nonce wrong length", {"hp_enc": {"alg": jobcrypto.ALG,
                                           "nonce": "AAAAAAAAAAA=",
                                           "ct": "AAAAAAAAAAAAAAAAAAAAAA=="}}),
        ("ct missing", {"hp_enc": {"alg": jobcrypto.ALG,
                                   "nonce": "AAAAAAAAAAAAAAA="}}),
        ("ct bad base64", {"hp_enc": {"alg": jobcrypto.ALG,
                                      "nonce": "AAAAAAAAAAAAAAA=",
                                      "ct": "@@@"}}),
        ("ct shorter than tag", {"hp_enc": {"alg": jobcrypto.ALG,
                                            "nonce": "AAAAAAAAAAAAAAA=",
                                            "ct": "AAAAAAAAAAA="}}),
    ]

    def test_malformed_envelopes_rejected_cleanly(self):
        for name, payload in self.MALFORMED:
            with self.subTest(shape=name):
                with self.assertRaises(JobCryptoError):
                    jobcrypto.decrypt_body(payload, SECRET,
                                           "job-1", "")

    def test_tampered_ciphertext_fails_at_signature_step(self):
        # Flip one ciphertext character in the transmitted body:
        # the outer HMAC no longer matches, so verification (the
        # step BEFORE decryption) is what rejects it.
        wire = jobcrypto.encrypt_body(_signed_job(), SECRET,
                                      "job-1", "", _sign)
        env = json.loads(wire[:wire.rfind(',"sig":"')] + "}")
        ct = env["hp_enc"]["ct"]
        env["hp_enc"]["ct"] = ("A" if ct[0] != "A" else "B") + ct[1:]
        tampered = json.dumps(env, separators=(",", ":")) \
            + wire[wire.rfind(',"sig":"'):]
        with self.assertRaises(ValueError) as cm:
            verify_body_keyed(tampered, {"": SECRET})
        self.assertNotIsInstance(cm.exception, JobCryptoError)


class CryptoGuardLegsTest(unittest.TestCase):
    """Queue A refill: jobcrypto's guard legs
    (coverage run 40189711740: _job_key 87,
    hkdf 72, is_envelope 287, encrypt_body 301).
    A non-string secret, a non-string signed
    body and a non-object payload are refused
    with the module's own error, and hkdf's
    missing salt is the RFC's string of zeros.
    """

    def test_non_string_secret_is_refused(self):
        with self.assertRaises(JobCryptoError):
            jobcrypto._job_key(b"bytes-not-str", b"\x00" * 12)

    def test_hkdf_none_salt_uses_zeros(self):
        self.assertEqual(
            jobcrypto.hkdf(b"ikm", None, b"info", 32),
            jobcrypto.hkdf(b"ikm", b"\x00" * 48, b"info", 32))

    def test_is_envelope_non_dict(self):
        self.assertFalse(jobcrypto.is_envelope("nope"))
        self.assertFalse(jobcrypto.is_envelope(None))

    def test_encrypt_body_non_string_is_refused(self):
        with self.assertRaises(JobCryptoError):
            jobcrypto.encrypt_body(
                {"not": "text"}, "s" * 40, "j", "",
                sign=lambda p, s: "x")


if __name__ == "__main__":
    unittest.main()
