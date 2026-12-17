#!/usr/bin/env python3
"""Build review booklets (PDF) from plain-text problem files.

Usage
  python tools/build.py COURSE_DIR              build everything that has sources
  python tools/build.py COURSE_DIR --only practice|exams|knowledge
  python tools/build.py COURSE_DIR --keep-html  keep the intermediate .md/.html

COURSE_DIR layout (see examples/demo-course):
  course.json        {"code": "MAT188", "title": "Linear Algebra", "set_name": "Final Review"}
  knowledge.tex      optional: the knowledge booklet (LaTeX)
  problems/*.txt     practice problems, in the format described in docs/problem-format.md
  exams/*.txt        optional: past exams retyped in the same format, one file per exam
  fig/               figures referenced from problems as ![](fig/name.png){width=40%}

Output goes to COURSE_DIR/output/.
Needs: pandoc, and Chrome / Chromium / Edge for printing (LaTeX only for knowledge.tex).
Runs the same on macOS, Windows and Linux.
"""
import argparse
import html
import json
import os
import platform
import re
import shutil
import subprocess
import sys
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
CSS = KIT / "templates" / "style.css"
KATEX_CDN = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/"

LEVELS = {"1": "Warm-up", "2": "Core", "3": "Exam prep", "4": "Exam level"}


# --------------------------------------------------------------------------- parsing

class Problem:
    def __init__(self, pid, level, source, ref, topic):
        self.id, self.level, self.source, self.ref, self.topic = pid, level, source, ref, topic
        self.q = self.a = self.s = ""


class Topic:
    def __init__(self, key, title, where="", finals=""):
        self.key, self.title, self.where, self.finals = key, title, where, finals
        self.problems = []


def parse(files):
    """Parse problem files into a list of Topics (in file order)."""
    topics, cur_topic, cur, part = [], None, None, None
    buf = {"q": [], "a": [], "s": []}

    def close():
        nonlocal cur
        if cur:
            cur.q, cur.a, cur.s = ("\n".join(buf[k]).strip() for k in "qas")
            # Each bolded step name ("**Step.**") starts its own paragraph.
            cur.s = re.sub(r"(?<!\n)\n(?=\*\*)", "\n\n", cur.s)
            cur.topic.problems.append(cur)
        cur = None
        for k in buf:
            buf[k] = []

    for f in files:
        for n, line in enumerate(Path(f).read_text(encoding="utf-8").splitlines(), 1):
            if line.startswith("### "):
                close()
                parts = [p.strip() for p in line[4:].split("|")] + ["", "", ""]
                cur_topic = Topic(*parts[:4])
                topics.append(cur_topic)
            elif line.startswith("=== "):
                close()
                parts = [p.strip() for p in line[4:].split("|")] + ["", "", "", ""]
                if cur_topic is None:
                    cur_topic = Topic("", "")
                    topics.append(cur_topic)
                if parts[1] and parts[1] not in LEVELS:
                    sys.exit(f"{f}:{n}: level must be 1-4, got {parts[1]!r}")
                cur = Problem(parts[0], parts[1], parts[2], parts[3], cur_topic)
                part = None
            elif cur and line.strip() in ("Q:", "A:", "S:"):
                part = line.strip()[0].lower()
            elif cur and part:
                buf[part].append(line)
            elif line.strip() and not line.startswith("#"):
                sys.exit(f"{f}:{n}: text outside a problem block: {line[:60]!r}")
    close()
    for t in topics:
        for p in t.problems:
            if not p.q:
                sys.exit(f"Problem {p.id} has no Q: section")
    return [t for t in topics if t.problems]


# --------------------------------------------------------------------------- markdown

def pill(level):
    if not level:
        return ""
    return f'<span class="lv lv{level}">L{level} · {LEVELS[level]}</span>'


def tag(p):
    bits = [html.escape(x) for x in (p.source, p.ref) if x]
    return f'<span class="src">{" · ".join(bits)}</span>' if bits else ""


def cover(course, subtitle, intro, title=None):
    title = title or f'{course.get("code", "")} {course.get("set_name", "Final Review")}'.strip()
    lines = [f'<div class="cover"><h1>{html.escape(title)}</h1>',
             f'<p class="sub">{html.escape(course.get("title", ""))}</p>',
             f'<p class="sub2">{html.escape(subtitle)}</p></div>', "", intro, ""]
    return "\n".join(lines)


def weight_table(topics):
    rows = "".join(
        f"<tr><td>{html.escape(t.key)}</td><td>{html.escape(t.title)}</td>"
        f"<td>{html.escape(t.where)}</td><td>{len(t.problems)}</td>"
        f"<td>{html.escape(t.finals)}</td></tr>" for t in topics)
    return ('<table class="weights"><colgroup><col style="width:6%"><col style="width:30%">'
            '<col style="width:18%"><col style="width:6%"><col style="width:40%"></colgroup>'
            "<thead><tr><th></th><th>Topic</th><th>Where</th><th>#</th><th>How finals test it</th>"
            f"</tr></thead><tbody>{rows}</tbody></table>")


def legend():
    pills = " ".join(pill(k) for k in LEVELS)
    return ("## How to use this booklet\n\n"
            "Work each topic top to bottom: problems build on each other. Try every problem before "
            "opening the answers booklet. If a Level 3–4 problem stalls you for more than 15 minutes, "
            "read only the first step of its solution and try again.\n\n"
            f"**Levels:** {pills}\n\n"
            "**Sources:** *Assignment N Qx* = from your coursework; *Final 20xx Qy style* = modelled on "
            "a past final; *Original* = written for this booklet; textbook references as cited.\n")


def topic_heading(t):
    head = f"## {t.key + '. ' if t.key else ''}{t.title or 'Problems'}"
    meta = " · ".join(x for x in (t.where, t.finals) if x)
    return head + (f"\n\n*{meta}*" if meta else "")


def problems_md(course, topics):
    out = [cover(course, "Practice problems", ""), legend(), "### Topic weighting",
           weight_table(topics), '\n<div class="pb"></div>\n']
    for t in topics:
        out.append(topic_heading(t))
        for p in t.problems:
            out += [f'::: {{.prob}}\n**{p.id}** {pill(p.level)} {tag(p)}\n\n{p.q}\n:::', ""]
    return "\n\n".join(out)


def answers_md(course, topics):
    out = [cover(course, "Answers and worked solutions", ""), "## Part 1 · Answer key", ""]
    for t in topics:
        out.append(f"**{t.key + '. ' if t.key else ''}{t.title}**\n")
        for p in t.problems:
            out.append(f"- **{p.id}**: {p.a or '(see solution)'}")
        out.append("")
    out += ['<div class="pb"></div>', "## Part 2 · Worked solutions"]
    for t in topics:
        out.append(topic_heading(t))
        for p in t.problems:
            out += [f"### {p.id} {pill(p.level)}",
                    f"::: {{.qbox}}\n{p.q}\n:::", p.s or "",
                    f"::: {{.ansbox}}\n**Answer.** {p.a}\n:::" if p.a else "", ""]
    return "\n\n".join(out)


def exam_md(course, name, topics, answered):
    sub = "Answered, with worked solutions" if answered else "Questions only"
    out = [cover(course, sub, "", title=f'{course.get("code", "")} Past Exam {name}')]
    for t in topics:
        if t.title:
            out.append(topic_heading(t))
        for p in t.problems:
            marks = f' <span class="src">[{html.escape(p.ref)}]</span>' if p.ref else ""
            if answered:
                out += [f"### {p.id}{marks}", f"::: {{.qbox}}\n{p.q}\n:::", p.s or "",
                        f"::: {{.ansbox}}\n**Answer.** {p.a}\n:::" if p.a else ""]
            else:
                out += [f'::: {{.prob}}\n**{p.id}**{marks}\n\n{p.q}\n:::']
    if answered:
        out.append(f"\n*{html.escape(course.get('solutions_note', 'Solutions are unofficial unless stated; check them against your instructor where possible.'))}*")
    return "\n\n".join(out)


# --------------------------------------------------------------------------- rendering

def find_browser():
    if os.environ.get("CHROME"):
        return os.environ["CHROME"]
    for name in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser",
                 "chrome", "msedge", "microsoft-edge"):
        if shutil.which(name):
            return shutil.which(name)
    candidates = {
        "Darwin": ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                   "/Applications/Chromium.app/Contents/MacOS/Chromium",
                   "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"],
        "Windows": [os.path.expandvars(p) for p in (
            r"%ProgramFiles%\Google\Chrome\Application\chrome.exe",
            r"%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe",
            r"%LocalAppData%\Google\Chrome\Application\chrome.exe",
            r"%ProgramFiles(x86)%\Microsoft\Edge\Application\msedge.exe",
            r"%ProgramFiles%\Microsoft\Edge\Application\msedge.exe")],
    }.get(platform.system(), [])
    for c in candidates:
        if Path(c).exists():
            return c
    sys.exit("No Chrome, Chromium or Edge found. Install one, or set CHROME=/path/to/browser.")


def katex_url():
    local = KIT / "node_modules" / "katex" / "dist"
    return local.as_uri() + "/" if local.exists() else KATEX_CDN


def need(tool):
    if not shutil.which(tool):
        sys.exit(f"`{tool}` is not installed. Run: python tools/check_env.py")


def render(md_text, pdf_path, title, workdir, keep):
    need("pandoc")
    stem = pdf_path.with_suffix("")
    md, page = Path(str(stem) + ".md"), Path(str(stem) + ".html")
    md.write_text(md_text, encoding="utf-8")
    subprocess.run(["pandoc", str(md), "-f", "markdown+tex_math_dollars-fancy_lists", "-t", "html5",
                    "-s", f"--katex={katex_url()}",
                    "--css", CSS.as_uri(), "--resource-path", str(workdir),
                    "--metadata", f"title={title}", "-V", "title=", "-o", str(page)],
                   check=True, cwd=workdir)
    # Make relative figure paths resolve from the course folder.
    txt = page.read_text(encoding="utf-8")
    txt = txt.replace("<head>", f'<head>\n<base href="{workdir.resolve().as_uri()}/">', 1)
    page.write_text(txt, encoding="utf-8")
    subprocess.run([find_browser(), "--headless=new", "--no-sandbox", "--disable-gpu",
                    "--allow-file-access-from-files", "--virtual-time-budget=20000",
                    "--no-pdf-header-footer", f"--print-to-pdf={pdf_path}", page.as_uri()],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    if not keep:
        md.unlink()
        page.unlink()
    check_math(pdf_path)
    print("  ->", pdf_path)


def pdf_text(pdf):
    try:
        try:
            import pymupdf
        except ImportError:
            import fitz as pymupdf
        with pymupdf.open(pdf) as d:
            return "".join(pg.get_text() for pg in d)
    except ImportError:
        if shutil.which("pdftotext"):
            return subprocess.run(["pdftotext", str(pdf), "-"], capture_output=True,
                                  text=True).stdout
    return None


def check_math(pdf):
    text = pdf_text(pdf)
    if text is None:
        print("  (install pymupdf to check for unrendered math)")
        return
    bad = len(re.findall(r"\\\(|\\\[|\\frac|\\vec|\\begin\{|\$\\", text))
    if bad:
        print(f"  ! {pdf.name}: {bad} spot(s) of unrendered math. Check the KaTeX path/network "
              "and look for unbalanced $ in the sources.")


def build_knowledge(cdir, out, course):
    tex = cdir / "knowledge.tex"
    if not tex.exists():
        return
    build = cdir / "build"
    build.mkdir(exist_ok=True)
    if shutil.which("latexmk") and shutil.which("perl"):
        cmd = [["latexmk", "-pdf", "-interaction=nonstopmode", "-halt-on-error",
                f"-outdir={build}", str(tex)]]
    else:
        need("pdflatex")
        cmd = [["pdflatex", "-interaction=nonstopmode", "-halt-on-error",
                f"-output-directory={build}", str(tex)]] * 2
    for c in cmd:
        r = subprocess.run(c, cwd=cdir, capture_output=True, text=True)
        if r.returncode != 0:
            print(r.stdout[-3000:])
            sys.exit("LaTeX failed (log above).")
    dest = out / f"{course['code']} {course.get('set_name', 'Final Review')} - Knowledge.pdf"
    shutil.copy(build / "knowledge.pdf", dest)
    print("  ->", dest)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("course_dir", type=Path)
    ap.add_argument("--only", choices=["practice", "exams", "knowledge"])
    ap.add_argument("--keep-html", action="store_true")
    a = ap.parse_args()

    cdir = a.course_dir.resolve()
    try:
        course = json.loads((cdir / "course.json").read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        sys.exit(f"Need a valid {cdir / 'course.json'}: {e}")
    course.setdefault("code", cdir.name)
    name = f"{course['code']} {course.get('set_name', 'Final Review')}"
    out = cdir / "output"
    out.mkdir(exist_ok=True)

    if a.only in (None, "knowledge"):
        build_knowledge(cdir, out, course)

    if a.only in (None, "practice"):
        files = sorted((cdir / "problems").glob("*.txt"))
        if files:
            topics = parse(files)
            n = sum(len(t.problems) for t in topics)
            print(f"{n} problems in {len(topics)} topics")
            render(problems_md(course, topics), out / f"{name} - Problems.pdf",
                   f"{name} - Problems", cdir, a.keep_html)
            render(answers_md(course, topics), out / f"{name} - Answers.pdf",
                   f"{name} - Answers", cdir, a.keep_html)

    if a.only in (None, "exams"):
        for f in sorted((cdir / "exams").glob("*.txt")):
            topics = parse([f])
            base = f"{course['code']} Past Exam {f.stem}"
            render(exam_md(course, f.stem, topics, False), out / f"{base} - Questions.pdf",
                   base, cdir, a.keep_html)
            render(exam_md(course, f.stem, topics, True), out / f"{base} - Answered.pdf",
                   base, cdir, a.keep_html)


if __name__ == "__main__":
    main()
