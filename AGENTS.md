# exam-review-kit: instructions for AI agents

You are helping a student prepare for an exam. This repository gives you a tested workflow and a build pipeline that turns plain-text problem files into clean, typeset PDF booklets. Any agent that can read files and run a shell can follow it.

## Pick the workflow

| The student asks for… | Follow |
|---|---|
| Full final-exam review: notes + practice + answers + past exams | [workflows/final-review.md](workflows/final-review.md) |
| Practice problems for some weeks / a midterm | [workflows/practice-set.md](workflows/practice-set.md) |

Both write sources in the format in [docs/problem-format.md](docs/problem-format.md) and build with:

```bash
python tools/build.py courses/<CODE>          # all booklets that have sources
python tools/check_env.py                     # if anything is missing
```

## Ground rules

1. **Sources first, writing second.** Inventory the course materials before you write a single problem. Booklets built from thin sources look polished and teach nothing.
2. **Stay in scope (strict).** The current term's course materials define scope: schedule, syllabus, Required pages and videos, tutorials, extras, assignments, review sessions and the formula sheet. Past exams and textbooks are never evidence that a topic is in scope, and anything this term marks removed, optional or "not tested" stays out. Before building, list every topic with its current-term source; a topic with no source is out. Borderline items (optional, or only on the formula sheet) are kept but labelled borderline. When unsure, ask the student before editing any existing file. Full rule: [docs/scope.md](docs/scope.md).
3. **Verify every answer** with code (SymPy, NumPy, or a direct numeric check) before building. Fix the text wherever the check disagrees. Save the checks as `courses/<CODE>/verify.py` so they can be re-run.
4. **Show the full process in every worked example.** Write for a student seeing the idea for the first time: the exact question first (copied from its source), then which result or method applies and how to recognise it, then every algebra and calculus step with no jumps, then the final answer and a one-line check. Define notation at first use. "Compact" means no padding or repetition, never skipped steps: if it is too long, cut examples, not steps. Full rule: [docs/worked-examples.md](docs/worked-examples.md).
5. **Math is always real math.** `$...$` / `$$...$$` in problem files, LaTeX in `knowledge.tex`. Never ASCII math like `x^2/3` or `sqrt(x)`.
6. **Use the instructor's notation** (from their slides and notes), not the textbook's, when they differ.
7. **Be honest about solutions.** If past exams came without official solutions, say the solutions are your own. Never present a guess as the official answer.
8. **Look at what you built.** Run `python tools/contact_sheet.py sheet.png output/*.pdf` and inspect the image: math must be typeset, nothing cut off, no empty pages.
9. **Rebuild, don't append.** Keep all sources in `courses/<CODE>/`. When the student asks for more, edit the sources and rebuild, skipping duplicates.
10. Course materials are copyrighted by their instructors. Booklets are for the student's personal study; don't publish course PDFs or retyped exams.

## Where course materials come from

Ask once where the student keeps them if it is unclear. Use every source available to you:

- **A folder the student gives you** (slides, notes, assignments, solutions, past exams). Convention: `courses/<CODE>/materials/`.
- **A Canvas LMS sync folder** made by [canvas-sync](https://github.com/KaiZheng822/canvas-sync) (see its AGENTS.md for how to request files). Never ask for or handle an LMS access token.
- **The LMS in a browser**, if you have browser access and the student is signed in: Home, Syllabus, Modules (every item), Pages, Files, Announcements, and any "Final Exam Information" page, plus external links (Drive folders, course websites).
- **Past-exam banks** for the student's school. For example, U of T Engineering students have `https://courses.skule.ca/course/<COURSECODE>`. Ask the student what their school has.

PDFs without a text layer (scans) must be read as page images; `pdftotext -layout` handles the rest.
