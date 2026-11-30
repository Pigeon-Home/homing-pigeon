# The statistics display line rounds its percentage: a supposition, stated before the change

Written 2026-11-29, before any code was changed, under the
project's supposition first rule: the prediction is recorded
before the measurement exists, and the conclusions stand
below it in this same note once the work is done.

## The settled rule this serves

Settled by the conductor on 2026-11-29 and already stated in
the statistics record itself: figures in this project's
documents and reports are rounded for human readability,
percentages to one decimal place, and the tree's non-latent
share is always referred to as the non-latent number itself
at one decimal. For the standing audit figure that form is
96.3, where the measured figure is 96.31.

## The problem

The statistics record's display line still reads 96.31%.
The line is not written by hand: runner/tools/refresh_figures.py
renders it from the record's facts, and the guard test holds
the printed line equal to the rendered one. A hand edit of
the printed line to 96.3% therefore fails the guard, and did:
11 tests failed on the attempt and the edit was reverted.
The rounding belongs in the generator, where the display
line is built.

## The supposition

1. The only place a percentage is rendered for display is
   the helper that formats the non-latent fact inside
   display_line. The figure slots carry counts and dates
   only; no slot renders a percentage. Changing that one
   helper to round to one decimal will move the display
   line and nothing else.
2. With the helper rounding, the rendered line for the
   standing facts (non_latent_percent 96.31) becomes the
   line ending "at 96.3% non-latent code", and updating the
   record's printed display line to exactly that string
   makes the guard pass again, with the facts block itself
   untouched: the audit's measured figure stays in the
   facts at its full precision, and only the display rounds.
3. The affected tests are the ones that pin the rendering:
   the display line pins in runner/tests/test_refresh_figures_commits.py
   carry a synthetic fact of 96.16 and expect the line to
   end "at 96.16% non-latent code". Under the rounding those
   2 pins become 96.2. No other test in the figure suites is
   expected to move, because no other test renders a
   percentage from the facts.
4. The full figure guard suite (runner/tests/test_doc_figure_slots.py
   and runner/tests/test_refresh_figures_commits.py) and the
   doc guards will pass after the change, and a run of
   refresh_figures.py in check mode over the tree will
   report no problems.
5. New unit tests pinning the rounding itself (the standing
   figure, a figure that rounds up, a whole figure, and the
   facts keeping their full precision while the display
   rounds) will pass with the change and would fail without
   it, which is the proof of work this change carries.

If any part of this supposition fails, the failure and the
numbers stand recorded below, and the change follows what
the numbers support.

## Conclusions

(To be written after the change is made and measured.)
