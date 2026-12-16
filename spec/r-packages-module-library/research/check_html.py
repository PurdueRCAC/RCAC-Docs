"""Built-HTML checks for the r-packages-module-library job (run after `mkdocs build`).

Usage (from the repo root):
  .venv/bin/python -I spec/r-packages-module-library/research/check_html.py s3
      R2: tutorial section 3 in site/ is byte-identical to tutorial-s3-baseline.html
      (captured from the main build at 3528c111 before this job).
  .venv/bin/python -I spec/r-packages-module-library/research/check_html.py list
      R3/R4: on site/lifesciences/guides/r-packages/, the snippet rendered inside ONE
      numbered list (a real code block and a 4-row table inside an <li>), no literal
      Markdown or include marker leaked, and the title and `Using RStudio` H2 survive.
Exit 0 = pass, 1 = fail (reason printed).
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).resolve().parent
SITE = pathlib.Path("site")


def fail(msg):
    print("FAIL:", msg)
    sys.exit(1)


def section3():
    html = (SITE / "lifesciences/tutorials/r-bioconductor/index.html").read_text()
    m = re.search(r'<h2 id="3-where-your-packages-live">.*?(?=<h2 id=)', html, re.S)
    if not m:
        fail("tutorial heading '3-where-your-packages-live' not found")
    base = (HERE / "tutorial-s3-baseline.html").read_text()
    if m.group(0) != base:
        import difflib
        diff = difflib.unified_diff(base.splitlines(), m.group(0).splitlines(),
                                    "baseline", "built", lineterm="")
        print("\n".join(list(diff)[:60]))
        fail("tutorial section 3 HTML differs from baseline")
    print("PASS: tutorial section 3 unchanged")


def numbered_list():
    html = (SITE / "lifesciences/guides/r-packages/index.html").read_text()
    if "<h1>Installing R Packages</h1>" not in html:  # H1 renders from the nav label
        fail("H1 'Installing R Packages' missing")
    body = html[html.index('<article'):html.index('</article>')]
    if '<h2 id="using-rstudio">' not in body:
        fail("'## Using RStudio' heading (id using-rstudio) missing")
    for leak in ("--8<--", "| Order |", "|---|", "```"):
        if leak in body:
            fail(f"literal Markdown leaked into HTML: {leak!r}")
    ols = re.findall(r"<ol>.*?</ol>", body[:body.index('<h2 id="using-rstudio">')], re.S)
    if len(ols) != 1:
        fail(f"expected one numbered list before 'Using RStudio', found {len(ols)}")
    ol = ols[0]
    # Code blocks render as <table class="highlighttable"> (linenums: true), so count only
    # the rows of the plain data table.
    tables = re.findall(r"<table>(.*?)</table>", ol, re.S)
    if len(tables) != 1 or tables[0].count("<tr>") != 5:
        fail("library table (header + 4 rows) not rendered inside the numbered list")
    if "rcac-noble/3.23-4.6&quot;" not in ol or "<pre>" not in ol:
        fail(".libPaths() code block not rendered inside the numbered list")
    if "R searches these in order" not in ol:
        fail("snippet sentence missing from the numbered list")
    print("PASS: snippet renders inside the numbered list on r-packages")


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else ""
    {"s3": section3, "list": numbered_list}.get(mode, lambda: fail("mode must be s3 or list"))()
