"""Check that every passage in registered-report/ appears verbatim in the report PDF.

Usage: python3 scripts/check_quotes.py [report.pdf]
With no argument, downloads the PsyArXiv PDF. Requires `pdftotext` (poppler).
Spacing is ignored, because line breaks in the PDF are not meaningful.
"""
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

PDF_URL = "https://osf.io/download/6a22f64173a96b79c0343a89/"
ROOT = Path(__file__).resolve().parent.parent


def squash(text):
    return re.sub(r"\s+", "", text)


def report_text(pdf):
    text = subprocess.run(["pdftotext", "-layout", str(pdf), "-"],
                          capture_output=True, text=True, check=True).stdout
    lines = text.replace("\f", "\n").split("\n")
    return squash("".join(l for l in lines
                          if not re.match(r"\s*MULTI-?LAB INVESTIGATION", l)))


def strip_markup(text):
    text = re.sub(r"\^(\d)\^", r"\1", text)      # endnote superscripts
    return re.sub(r"\*\*|\\", "", text)          # bold, escapes


def missing_paragraphs(passage, report):
    chunks = re.split(r"\n\s*\n|\[…\]", strip_markup(passage))
    return [c.strip() for c in chunks if squash(c) and squash(c) not in report]


def main():
    if len(sys.argv) > 1:
        pdf = sys.argv[1]
    else:
        pdf = ROOT / "scripts" / "report.pdf"
        urllib.request.urlretrieve(PDF_URL, pdf)
    report = report_text(pdf)
    failed = 0
    files = [f for f in sorted((ROOT / "registered-report").glob("*.md"))
             if not f.name.startswith("_")]
    for f in files:
        for chunk in missing_paragraphs(f.read_text(encoding="utf8"), report):
            failed += 1
            print(f"MISMATCH {f.name}: {chunk[:100]}")
    print(f"{len(files)} passages checked, {failed} mismatched paragraphs")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
