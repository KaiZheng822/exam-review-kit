# Workflow: practice set for a range of weeks

A lighter version of [final-review.md](final-review.md) for a midterm, a problem-set week, or a few weeks the student is behind on. Produces only the **Problems** and **Answers** booklets.

In `course.json`, set `"set_name"` to something like `"Weeks 7-9 Practice Set"`; it becomes the PDF titles and file names.

## 1. Gather sources

Same sources as the full review (see [AGENTS.md](../AGENTS.md#where-course-materials-come-from)), but only what the weeks in scope need:

- The current term's schedule rows for those weeks, plus their Required pages and videos. **Only include what they list**, following the [scope rule](../docs/scope.md): make the scope table for these weeks first, keep Borderline topics labelled, and leave out anything marked removed, optional or "not tested". If a tool from outside the range is needed (e.g. the alternating series test for interval endpoints), keep it only where assignments or finals require it, with a short callout naming the problems that use it.
- Tutorial worksheets, assignments and solutions for those weeks, plus any instructor "extra practice" or exam-prep problems per topic.
- The recommended textbook problem list. Textbook checkpoint problems often lose their math in `pdftotext`; crop them as images instead (PyMuPDF: search the page for the stem text, clip ~100 pt below it), and use the answers at the back of the chapter to rebuild them.
- Past finals and the textbook, only to weight in-scope topics and set the exam level. A topic found only there is out.

When adding to an existing set, extract its problems first (`pdftotext "…- Problems.pdf" -`) and only add problems that fill a gap.

## 2. Plan, write, verify, build

Same as steps 3–6 and 8 of [final-review.md](final-review.md):

- up to 10 problems per topic, weighted by exam frequency, levels 1–4, sources tagged;
- problem files in `problems/`, in the [problem format](../docs/problem-format.md);
- full-process solutions per [docs/worked-examples.md](../docs/worked-examples.md): which method and why, every step, answer, one-line check;
- every answer checked in `verify.py`;
- figures from `make_figs.py`;
- `python tools/build.py courses/<CODE> --only practice`, then look at a contact sheet.

Good exam-level originals mirror real final patterns, e.g. a Maclaurin series found by two methods, evaluating a sum with a known series, polar area between curves, parametric collision problems.

## 3. Deliver

Point to the two PDFs, summarise the topic weighting and sources in a few lines, and say whether solutions are your own.
