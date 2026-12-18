# exam-review-kit

Turn a semester of course material into **final-exam review booklets** with your AI agent of choice:

- 📘 **Knowledge booklet**: every exam topic with definitions, boxed key results, step-by-step methods and common traps, typeset in LaTeX
- ✏️ **Practice problems**: warm-up → exam level, weighted by how often past finals test each topic
- ✅ **Answers**: one-line answer key + full worked solutions, every answer checked with code
- 📝 **Past exams**: clean question copies plus answered versions

![Preview of the demo booklets](docs/preview.png)

See the real output in [`docs/samples/`](docs/samples/), built from [`examples/demo-course`](examples/demo-course).

## How it works

The kit has two halves:

1. **A workflow for the agent** ([AGENTS.md](AGENTS.md) → [workflows/](workflows/)). It covers how to gather sources, weight topics from past finals, level the problems, verify answers, and check the output. This is the part that makes the booklets good instead of generic.
2. **A build pipeline** ([tools/build.py](tools/build.py)). The agent writes problems as [plain text with LaTeX math](docs/problem-format.md); the script turns them into consistent, well-typeset PDFs on macOS, Windows or Linux.

Works with any agent that can read files and run commands: terminal coding agents, IDE agents, or chat assistants with a code sandbox. Most of them read `AGENTS.md` automatically; otherwise tell yours: *"Read AGENTS.md and follow it."*

## Quick start

```bash
git clone https://github.com/KaiZheng822/exam-review-kit && cd exam-review-kit
pip install -r requirements.txt
python tools/check_env.py          # tells you what's missing and how to install it
python tools/build.py examples/demo-course     # try the demo → examples/demo-course/output/
```

Then for your own course:

```bash
cp -r examples/demo-course courses/MAT188
rm courses/MAT188/problems/* courses/MAT188/exams/*
# put slides, notes, assignments, past exams in courses/MAT188/materials/
```

and ask your agent:

> Read AGENTS.md. Make a full final review for MAT188 using courses/MAT188/materials. The final is Dec 18.

`courses/` is git-ignored, so your course materials never get pushed by accident.

## Requirements

| | Needed for | |
|---|---|---|
| Python 3.8+ | everything | `requirements.txt` adds PyMuPDF, Pillow, SymPy, matplotlib |
| [pandoc](https://pandoc.org/installing.html) | problem/answer booklets | |
| Chrome, Chromium or Edge | printing to PDF | found automatically; or set `CHROME=/path` |
| LaTeX (TeX Live / MacTeX / MiKTeX) | knowledge booklet | optional if you only want practice sets |
| Node (`npm install`) | offline math rendering | optional; otherwise KaTeX loads from a CDN |

`python tools/check_env.py` prints the exact install command for your OS.

## Repo layout

```
AGENTS.md                 entry point for agents
workflows/
  final-review.md         full review: knowledge + practice + answers + past exams
  practice-set.md         lighter: practice for a range of weeks / a midterm
docs/problem-format.md    the plain-text problem format
docs/scope.md             the strict scope rule: what may go in a booklet
docs/worked-examples.md   every example shows the full process, step by step
tools/
  build.py                problems/*.txt + exams/*.txt + knowledge.tex → PDFs
  contact_sheet.py        thumbnails of PDF pages, to eyeball the layout
  check_env.py            dependency check with install hints
templates/
  knowledge.tex           knowledge-booklet template (tcolorbox key results, methods, traps)
  style.css               print style for the HTML-rendered booklets (Letter paper)
examples/demo-course/     a complete small example: sources, verify.py, make_figs.py
```

## Pairs well with

[**canvas-sync**](https://github.com/KaiZheng822/canvas-sync): keeps a local copy of your Canvas LMS courses (Quercus, etc.) so your agent can pull slides and past exams on demand.

## A note on course materials

Slides, assignments and past exams belong to your instructors. Use this for your own studying, and don't publish booklets that reproduce course or exam content. Ask the instructor first if you want to share with your class.

## License

MIT
