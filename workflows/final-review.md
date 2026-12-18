# Workflow: full final-exam review

Produces, in `courses/<CODE>/output/`:

1. **Knowledge booklet** (`<CODE> Final Review - Knowledge.pdf`): concepts, definitions, methods and key results by exam topic, typeset in LaTeX. Key formulas live here; don't make a separate formula sheet.
2. **Problems booklet**: practice from warm-up to exam level.
3. **Answers booklet**: a one-line answer key, then full worked solutions.
4. **2–3 recommended past exams**, each as a clean *Questions* PDF and an *Answered* PDF.

Start a course folder from the demo:

```bash
cp -r examples/demo-course courses/MAT188      # then empty problems/ and exams/
cp templates/knowledge.tex courses/MAT188/
```

## 1. Gather sources (before writing anything)

Walk every source listed in [AGENTS.md](../AGENTS.md#where-course-materials-come-from) and make an **inventory**: lecture slides, instructor notes, tutorials, assignments and their solutions, midterms and solutions, review sessions, practice sets, external links, and past finals. Show the student the inventory briefly and confirm nothing's missing, then build from it.

Read these before planning:
- **Exam information** (format, length, allowed aids, formula sheet given or not, calculator rules). It goes at the front of the knowledge booklet.
- **Scope sources**: the current term's schedule, syllabus, Required pages and videos, tutorials, extras, assignments, review sessions and formula sheet. Only these define scope; note anything marked removed, optional or "not tested".
- **Past finals and term tests**: dump text with `pdftotext -layout`; read scans as images. Build a table of *topic × year → question and marks*. Prefer the most recent exams with the same instructor style. They set the level and weight in-scope topics; they never add a topic.

Then make the **scope table** from [docs/scope.md](../docs/scope.md): every topic with its current-term source, marked In, Borderline or Out. A topic with no current-term source is out, even if every past final tests it. Show the table to the student with the inventory. If anything is unclear, flag it and don't edit existing files until the student decides.

If you are adding to an existing set, list what it already covers first and skip duplicates.

## 2. Knowledge booklet (`knowledge.tex`)

- One `\section` per exam topic, in the order the final tests them.
- Each section: what the topic is; key definitions; main results in `keyresult` boxes; a step-by-step `method` box for each standard question type; the instructor's notation and conventions; a `trap` box of common mistakes.
- Worked examples follow [docs/worked-examples.md](../docs/worked-examples.md): exact question, which method and why, every step, answer, one-line check. Define notation at first use. Keep the booklet compact in content, never by skipping steps: cut examples, not steps.
- End with the topic-by-year frequency table and an exam-day checklist.
- Single column and roomy: readable beats compact.
- Real LaTeX only: `\frac`, `\vec`, `pmatrix`/`vmatrix`, `aligned`, `siunitx` for units. Figures via TikZ or matplotlib PNGs.
- Check every formula against the course sources.

## 3. Plan the practice problems

- Only topics marked In or Borderline in the scope table. Label Borderline topics as such in the topic header and the knowledge booklet.
- Up to **10 problems per topic**, weighted by how often finals test it; fewest for topics that are only a tool.
- Level each: **1** Warm-up, **2** Core, **3** Exam prep, **4** Exam level. Order so each builds on the last.
- Tag each source: textbook reference, `Assignment N Qx`, `Final 20xx Qy style`, or `Original`. Exam-level originals should mirror real final patterns.
- Cross-reference each problem to its knowledge-booklet section (`Knowledge §3`).
- If an assignment question is underspecified, add the missing condition and say so in the solution.

## 4. Write the problem files

`courses/<CODE>/problems/<topic>.txt`, in the [problem format](../docs/problem-format.md). Solutions follow [docs/worked-examples.md](../docs/worked-examples.md): the first step says which result or method applies and how to recognise it, then every step with no jumps, each with a bolded step name, then the answer, a sanity check (✓), and a *common mistake* note where students actually slip. Answered past exams follow the same rule.

## 5. Verify every answer

Write `courses/<CODE>/verify.py` that checks every final answer symbolically or numerically (see `examples/demo-course/verify.py`). It must print all OK before you build.

## 6. Figures

`courses/<CODE>/make_figs.py` with matplotlib (Agg backend), 160 dpi, about 3 in wide, axes drawn, equal aspect when geometry matters, key points marked. Save to `fig/` and reference as `![](fig/name.png){width=40%}`.

## 7. Recommended past exams

- Pick the 2–3 past finals (or term tests if there are no finals) closest to the coming exam: most recent, same instructor style, same scope.
- Retype each faithfully as `courses/<CODE>/exams/<Term>.txt` in the same format: one block per question, marks in the 4th header field (`=== 3 | | | 10 marks`), the official answer if one exists, otherwise your own verified solution.
- A question on an Out topic stays in the paper, but its answer is a **skip note** saying it is not in scope this term ([example](../docs/scope.md#what-past-exams-are-for)). Prefer exams where few questions need one.
- The build makes `<CODE> Past Exam <Term> - Questions.pdf` and `- Answered.pdf`. Set `solutions_note` in `course.json` to say whether solutions are official.
- No past exams available? Say so, and build a mock exam from your level-4 problems instead.

## 8. Build and check

```bash
python tools/build.py courses/<CODE>
python tools/contact_sheet.py sheet.png courses/<CODE>/output/*.pdf --pages 4
```

Look at the sheet. Fix and rebuild until math is typeset everywhere and nothing is cut off.

## 9. Deliver

Tell the student where the PDFs are, summarise the topic weighting and the sources in a few lines, and say clearly whether solutions are official or your own.
