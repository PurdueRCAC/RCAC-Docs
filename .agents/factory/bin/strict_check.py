#!/usr/bin/env python3
"""Gate a Zensical build log against the known-warning baseline.

The site is built with Zensical (it reads `mkdocs.yml` natively). Zensical reports
broken internal links/anchors as `Warning:` diagnostics but still exits 0, and the
production image builds without `--strict`, so such warnings would ship silently.
The factory therefore runs a full build itself as its build-integrity gate and
blocks only on warnings that are NOT already recorded in the baseline, i.e.
regressions the current change introduced. Pre-existing warnings are known debt
tracked in the baseline file.

Usage (run from the repo root):
    .venv/bin/zensical build --clean 2>&1 | .venv/bin/python .agents/factory/bin/strict_check.py
    # or from a captured log:
    .venv/bin/python .agents/factory/bin/strict_check.py build.log

Do NOT pass `--strict` to the gate build: Zensical's strict mode aborts on the FIRST
warning, so the log would list one regression (and tolerated baseline debt would
fail the build). A plain build reports every warning; this script is the arbiter.

Options:
    --baseline PATH   baseline file (default: .agents/factory/strict-baseline.txt)

A build can also fail *hard*: a template/config error, a crash (`Error:` lines and/or
a Python traceback), or a macro that failed to render (Zensical logs
`Macro rendering failed in <page>: ...` and carries on, so the page ships with the
macro unrendered). Those are never acceptable debt, so this gate fails on them
regardless of the baseline.

Warnings are normalized to `<message> [<page>]` (the line/column is dropped, so a
baseline entry survives unrelated edits above it). The legacy MkDocs log format
(`WARNING -  ...` / `ERROR -  ...`) is still understood.

Exit codes:
    0  no errors and no new warnings beyond the baseline (PASS)
    1  a build error/traceback/macro failure, or new warning(s) from this change (STOP)
    2  usage / I/O error (e.g. missing baseline file)
"""
from __future__ import annotations

# Standard libs
import argparse
import re
import sys
from pathlib import Path

# Public interface
__all__ = ["main", "extract_warnings", "extract_errors", "load_baseline"]

# Zensical colors its diagnostics; strip ANSI escapes before matching.
_ANSI_RE = re.compile(r"\x1b\[[0-9;]*m")
# Zensical: "Warning: anchor does not exist", then "    ╭─[ contact.md:61:31 ]".
_Z_WARNING_RE = re.compile(r"^Warning:\s*(?P<msg>.*\S)\s*$")
_Z_ERROR_RE = re.compile(r"^Error:\s*(?P<msg>.*\S)\s*$")
_Z_LOCATION_RE = re.compile(r"^\s*╭─\[\s*(?P<path>.+?)(?::\d+){0,2}\s*\]\s*$")
_Z_MACRO_RE = re.compile(r"^Macro rendering failed in (?P<msg>.*\S)\s*$")
# Legacy MkDocs: "WARNING -  <message>" / "ERROR    -  <message>".
_WARNING_RE = re.compile(r"^WARNING\s*-\s*(?P<msg>.*\S)\s*$")
_ERROR_RE = re.compile(r"^ERROR\s*-\s*(?P<msg>.*\S)\s*$")


def _lines(text: str) -> list[str]:
    return _ANSI_RE.sub("", text).splitlines()


def extract_warnings(text: str) -> set[str]:
    """Return the set of normalized warning messages found in a build log."""
    out: set[str] = set()
    lines = _lines(text)
    for i, line in enumerate(lines):
        m = _WARNING_RE.match(line)
        if m:
            out.add(m.group("msg").strip())
            continue
        m = _Z_WARNING_RE.match(line)
        if m:
            msg = m.group("msg").strip()
            for nxt in lines[i + 1 : i + 3]:
                loc = _Z_LOCATION_RE.match(nxt)
                if loc:
                    msg = f"{msg} [{loc.group('path').strip()}]"
                    break
            out.add(msg)
    return out


def extract_errors(text: str) -> set[str]:
    """Return hard-failure signals (errors, macro failures, a crash) in a build log.

    These indicate the build did not succeed (e.g. an unescaped ``{{ }}`` in published
    content hitting the macros pass). They are never baseline debt.
    """
    out: set[str] = set()
    for line in _lines(text):
        for rx, prefix in ((_ERROR_RE, ""), (_Z_ERROR_RE, ""), (_Z_MACRO_RE, "macro failed in ")):
            m = rx.match(line)
            if m:
                out.add(prefix + m.group("msg").strip())
    if "Traceback (most recent call last):" in text:
        out.add("Python traceback in build output (the build crashed)")
    return out


def load_baseline(path: Path) -> set[str]:
    """Return the set of baseline warning messages (ignoring '#' and blanks)."""
    out: set[str] = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        out.add(stripped)
    return out


def main(argv: list[str]) -> int:
    default_baseline = Path(__file__).resolve().parent.parent / "strict-baseline.txt"
    ap = argparse.ArgumentParser(description="Gate a Zensical build log against the warning baseline.")
    ap.add_argument("log", nargs="?", help="build log file (default: read stdin)")
    ap.add_argument("--baseline", default=str(default_baseline), help="baseline file path")
    args = ap.parse_args(argv)

    baseline_path = Path(args.baseline)
    try:
        baseline = load_baseline(baseline_path)
    except OSError as exc:
        print(f"cannot read baseline {baseline_path}: {exc}", file=sys.stderr)
        return 2

    try:
        text = Path(args.log).read_text(encoding="utf-8") if args.log else sys.stdin.read()
    except OSError as exc:
        print(f"cannot read log {args.log}: {exc}", file=sys.stderr)
        return 2

    found = extract_warnings(text)
    errors = sorted(extract_errors(text))
    new = sorted(found - baseline)
    fixed = sorted(baseline - found)

    if errors:
        print(f"FAIL: {len(errors)} build error(s) — the build did not succeed cleanly:")
        for msg in errors:
            print(f"  ! {msg}")
        print(
            "\nErrors are never baseline debt. Fix the build — a common cause here is an "
            "unescaped '{{' / '{%' in published content hitting the macros/Jinja pass "
            "(publish verbatim config via a '--8<--' include instead), a template/config "
            "error, or a crash."
        )
        return 1

    if new:
        print(f"FAIL: {len(new)} new build warning(s) introduced by this change:")
        for msg in new:
            print(f"  + {msg}")
        print(
            "\nFix the broken link/target/nav, or (if intentional and pre-existing) "
            "record it in .agents/factory/strict-baseline.txt with justification."
        )
        return 1

    print(f"PASS: no new build warnings ({len(found)} present, all in baseline of {len(baseline)}).")
    if fixed:
        print(
            f"Note: {len(fixed)} baseline warning(s) no longer appear — consider deleting "
            "them from strict-baseline.txt so the debt count only shrinks:"
        )
        for msg in fixed:
            print(f"  - {msg}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
