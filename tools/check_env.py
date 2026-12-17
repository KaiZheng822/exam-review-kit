#!/usr/bin/env python3
"""Check that everything the build needs is installed, and say how to get what's missing."""
import importlib.util
import platform
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
OS = platform.system()

HINTS = {
    "pandoc": {"Darwin": "brew install pandoc", "Windows": "winget install JohnMacFarlane.Pandoc",
               "Linux": "sudo apt install pandoc   (or your distro's package)"},
    "latex": {"Darwin": "brew install --cask mactex-no-gui   (or BasicTeX + tlmgr install tcolorbox siunitx latexmk)",
              "Windows": "winget install MiKTeX.MiKTeX   (packages install on first use)",
              "Linux": "sudo apt install texlive-latex-extra texlive-science latexmk"},
    "browser": {"Darwin": "install Google Chrome", "Windows": "Edge is already there; or install Chrome",
                "Linux": "sudo apt install chromium   (or google-chrome)"},
}


def row(ok, name, detail):
    print(f"  {'OK ' if ok else '-- '} {name:<26} {detail}")
    return ok


def main():
    print(f"exam-review-kit environment check ({OS}, Python {platform.python_version()})\n")
    good = True
    good &= row(sys.version_info >= (3, 8), "python >= 3.8", sys.executable)

    p = shutil.which("pandoc")
    good &= row(bool(p), "pandoc", p or HINTS["pandoc"].get(OS, ""))

    import build  # noqa: E402  (find_browser exits if none)
    try:
        b = build.find_browser()
        row(True, "Chrome / Chromium / Edge", b)
    except SystemExit:
        good &= row(False, "Chrome / Chromium / Edge", HINTS["browser"].get(OS, ""))

    tex = shutil.which("latexmk") or shutil.which("pdflatex")
    row(bool(tex), "LaTeX (knowledge booklet)", tex or HINTS["latex"].get(OS, "") + "  [optional]")

    local = (Path(build.KIT) / "node_modules" / "katex").exists()
    row(True, "KaTeX", "local copy" if local else "CDN (needs internet while building; "
        "`npm install` in the repo for offline)")

    for mod, why in (("pymupdf", "math check + contact sheets"), ("PIL", "contact sheets"),
                     ("sympy", "answer verification"), ("matplotlib", "figures")):
        found = importlib.util.find_spec(mod) or (mod == "pymupdf" and importlib.util.find_spec("fitz"))
        row(bool(found), mod, why if found else f"pip install -r requirements.txt  ({why})")

    print("\nReady to build." if good else "\nInstall the missing required tools above, then run again.")
    sys.exit(0 if good else 1)


if __name__ == "__main__":
    main()
