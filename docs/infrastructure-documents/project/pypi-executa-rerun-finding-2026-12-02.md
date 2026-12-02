<!-- Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026 -->

# PyPI executa re-run finding: supposition, measurement, conclusion

Written 2026-12-02, before the fix, per the standing
supposition-first rule.

## Supposition (written before the fix, per the standing rule)

The pypi-publish-executa leg in .github/workflows/build.yml will
fail on every release after the first successful publish of
homing-pigeon-executa 0.2.0, because the leg rebuilds the same
0.2.0 wheel and sdist on every tag and uploads them with no
skip-if-exists handling, and PyPI refuses a reused filename with
a 400 error. The main package leg, pypi-publish, does not hit
this because the runner package version changes on every release
(2026-12-02), so its filenames are new each time. If the
supposition holds: (a) the executa leg of the tag build for
release 4.0.38.17 (2026-12-02) failed with exactly that 400, (b)
the live 0.2.0 files on PyPI stand unchanged by that failure, and
(c) neither the workflow nor the publish action inputs in the
tree carry any skip-existing setting today.

## Measurement

Recorded by the ship lane that closed release 4.0.38.17
(2026-12-02), in the ship state record outside this repository,
and read back from the tree here on 2026-12-02:

- The tag build's publish jobs for that release (2026-12-02) all
  succeeded except pypi-publish-executa, which failed with PyPI
  400 "File already exists": the leg rebuilt
  homing-pigeon-executa 0.2.0 and PyPI refuses a reused filename.
  The cut therefore returned a failure exit solely on this leg.
- The live executa 0.2.0 on PyPI, first published 2026-12-01,
  stands unchanged; nothing was overwritten.
- In the tree: packaging/anna-executa/pyproject.toml pins the
  executa version at 0.2.0, independent of the runner version in
  the root pyproject.toml, which changes on every release
  (2026-12-02). The pypi-publish-executa job in build.yml invokes
  pypa/gh-action-pypi-publish with only the optional token
  password input; no skip-existing input appears in either
  publish leg.

## Conclusion

To be written after the fix lands, in this same place.
