<!-- Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026 -->

# PyPI pipeline finding: supposition, measurement, conclusion

Written 2026-12-01 ~23:35 PST, before the fix, per the standing
supposition-first rule. Landed in the repository as its own commit
ahead of the code change, at the conductor's explicit go-ahead
(2026-12-01 ~23:37 PST, voice, repeated: "Begin. Execute. Push
PyPI forward.").

## Supposition (written before the fix, per the standing rule)

The release pipeline publishes the main runner package to PyPI on
every release but has no step at all for the Anna Executa package,
because that package's source does not live in the repository. If
true: (a) pigeon-home-runner on PyPI will be current with the latest
release, (b) homing-pigeon-executa will 404 on PyPI, and (c) no
workflow file will name the executa package.

## Measurement (all read first-hand, 2026-12-01 ~23:27 to 23:35 PST)

- Root pyproject.toml: the only package the repo builds is
  pigeon-home-runner, version 4.0.38.15.
- .github/workflows/build.yml, job pypi-publish (line ~1156):
  downloads the single artifact homing-pigeon-python (the root
  package's wheel and sdist), removes BUILD-PROVENANCE.json, and
  publishes with pypa/gh-action-pypi-publish using OIDC trusted
  publishing (id-token: write; no stored token). Nothing else is
  published by any workflow.
- PyPI live check: pigeon-home-runner info.version = 4.0.38.15,
  matching the repo: the main package IS current on every release.
  homing-pigeon-executa: HTTP 404. The project does not exist.
- The executa source lives OUTSIDE the repo, at
  ~/workspace/anna-app/pipe-build/project/executas/homing-pigeon/
  (a second copy under ~/workspace/anna-app/project/executas/):
  pyproject name homing-pigeon-executa, version 0.2.0, hatchling
  backend, script homing-pigeon = homing_pigeon_executa.plugin:main.
  Prebuilt dist/ wheel and sdist for 0.2.0 stand ready (built
  2026-11-26), and the 2026-11-25 install-failure record in
  ~/workspace/anna-app/install-failure-2026-11-25.md verifies the
  wheel installs and answers with all 6 tools.
- Token presence check (filenames and presence only, no values
  read): no ~/.pypirc; the Desktop credential folder
  (~/workspace/runner-vm/Desktop/) holds 14 credential files
  (cloudflare, DigitalOcean, GitHub, Hetzner, Vast, and others) and
  NO PyPI file; the Secure Vault holds no pypi.org login;
  ~/.config/uv holds only uv-receipt.json. The 2026-11-25 record
  states it plainly: "No token is stored anywhere, by his standing
  pattern: he supplies a fresh one per release through the secure
  credential route."

## Conclusion

The supposition holds on all three points. Anna's installer fails
because homing-pigeon-executa was never published, and no release
can ever publish it: the source is not in the tree and no workflow
names it. The conductor's memory that "PyPI has not been updated
in weeks" is true of the executa package only; the main runner
package is current at 4.0.38.15.

## The fix

1. Bring the executa package source into the repo (a proper drawer,
   no new root file), with its tests. Landed in
   packaging/anna-executa/ in the commit that follows this one.
2. Add a second publish leg beside pypi-publish in build.yml that
   builds the executa package and publishes it on the same tag,
   using OIDC trusted publishing like the main package. First
   publish of a new PyPI project cannot use OIDC until the project
   exists, so the first publish is either (a) one manual publish
   with a fresh account-scope token the conductor supplies through
   the Secure Vault, after which OIDC takes over, or (b) the
   conductor adds a "pending trusted publisher" for
   homing-pigeon-executa on PyPI pointing at this repo and
   workflow, after which no token is ever needed.
3. Publish 0.2.0 (the version Anna app 0.2.3 has frozen), then
   verify live: PyPI JSON returns 200 and a clean
   uv tool install homing-pigeon-executa==0.2.0 succeeds.
4. Proof of work: committed tests pinning that both publish legs
   exist and name the right packages, per the standing rule
   (runner/tests/test_pypi_publish_legs.py).

## Blockers, named by hand

- The conductor's hand: a PyPI token (route a) or the
  pending-publisher setup on pypi.org (route b), for the FIRST
  publish only. No token exists in any store checked.
- The go-ahead to run git, build, test and publish commands in
  the repo and anna-app trees: GIVEN by the conductor on
  2026-12-01 ~23:37 PST, after the security-hold warning was put
  to him in plain words.
- Anna email: HELD, per the conductor's updated instruction. The
  updated draft stands outside the repository.

## Outcome addendum (same night, with the fix commit)

- The first publish is DONE: homing-pigeon-executa 0.2.0 (wheel
  and sdist) was uploaded on 2026-12-01 with a token the conductor
  supplied for the purpose, used transiently and never stored;
  PyPI reports the release live and a clean install and import
  check passed. Anna's installer can now resolve the pin.
- The permanent leg (pypi-publish-executa in build.yml) carries
  both credential routes, each driven from GitHub with no browser
  sign-in at publish time: a PYPI_API_TOKEN repo secret while one
  is set (the secret itself is set through the GitHub API), and
  OIDC trusted publishing once a trusted publisher for
  homing-pigeon-executa is registered on PyPI, after which the
  secret can be deleted. Registering that publisher is the one
  remaining one-time step that PyPI offers only in its web
  settings; until it is done, the token route carries the leg.
