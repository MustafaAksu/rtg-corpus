#!/usr/bin/env python3
"""Read-only D2 annex accounting. Not a source, proof or semantic checker."""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sys
from typing import Any, Callable

FINDINGS = {f"A-{group}-{i:02d}" for group, n in
            (("DYAD", 24), ("NUMGEN", 24), ("DZT", 17)) for i in range(1, n + 1)}
L5_DATA = (
    ("DYAD.X1",574,"REWORD"),("NUMGEN.N-A",575,"REWORD"),("DYAD.X10",575,"REWORD"),
    ("NUMGEN.N-D",576,"KEEP"),("NUMGEN.N-B",577,"KEEP"),("NUMGEN.N-E",578,"REWORD"),
    ("DYAD.X8",579,"REWORD"),("DYAD.X2",581,"KEEP"),("NUMGEN.N-S2",582,"KEEP"),
    ("NUMGEN.N-L1",583,"REWORD"),("NUMGEN.N-L2",584,"KEEP"),("NUMGEN.N-L4",585,"KEEP"),
    ("NUMGEN.N-SC1",586,"KEEP"),("NUMGEN.N-R1",587,"REWORD"),("NUMGEN.N-R2",588,"REWORD"),
    ("DYAD.X4",589,"RETIRE"),("DYAD.X6",590,"RETIRE"),("NUMGEN.N-C",592,"KEEP"),
    ("NUMGEN.N-F",593,"REWORD"),("NUMGEN.N-C1",594,"KEEP"),("NUMGEN.N-D1",595,"REWORD"),
    ("NUMGEN.N-T1",596,"REWORD"),("AZ.A5",597,"KEEP"),("NUMGEN.N-I1",598,"RETIRE"),
)
L5 = {key: proposal for key, _, proposal in L5_DATA}
LINES = {key: line for key, line, _ in L5_DATA}
EDGES = {f"E{i:02d}" for i in range(1, 17)}
HEADERS = {
    "## 2. Draft treatment register": "findings",
    "## 3. Complete D2 L5 row-key split and proposed dispositions": "l5",
    "## 4. Selected actual-use edges and verification boundary": "edges",
}
ROUTES = {"AC", "OR", "SE"}


def check(data: bytes) -> dict[str, Any]:
    text = data.decode("utf-8", errors="strict")
    if "NOT READY FOR INDEPENDENT RECEIVING REVIEW" not in text:
        raise ValueError("Missing not-ready boundary")
    if "DRAFT_TREATMENT" not in text or "[SESSION] / NONCANONICAL" not in text:
        raise ValueError("Missing preparer status")
    found: dict[str, dict[str, Any]] = {k: {} for k in HEADERS.values()}
    seen_sections: set[str] = set()
    section: str | None = None
    fence: tuple[str, int] | None = None
    for number, line in enumerate(text.splitlines(), 1):
        match = re.match(r"^\s*(`{3,}|~{3,})(.*)$", line)
        if match:
            mark, suffix = match.groups()
            if fence is None:
                fence = (mark[0], len(mark))
            elif mark[0] == fence[0] and len(mark) >= fence[1] and not suffix.strip():
                fence = None
            continue
        if fence is not None:
            continue
        if line.startswith("## "):
            section = HEADERS.get(line)
            if section:
                if section in seen_sections:
                    raise ValueError(f"Repeated section: {section}")
                seen_sections.add(section)
            continue
        if not section or not line.startswith("|"):
            continue
        cells = [s.strip() for s in line.strip().strip("|").split("|")]
        key = cells[0]
        if key in {"Original key", "L5 key", "Edge"} or re.fullmatch(r"[-: ]+", key):
            continue
        if len(cells) != 4:
            raise ValueError(f"Malformed row at line {number}")
        if key in found[section]:
            raise ValueError(f"Duplicate {section} key: {key}")
        if section == "findings":
            if key not in FINDINGS or not set(cells[1].split("+")).issubset(ROUTES):
                raise ValueError(f"Unexpected finding or route: {key}")
            found[section][key] = number
        elif section == "l5":
            if key not in L5 or cells[2] != L5[key]:
                raise ValueError(f"Unexpected L5 proposal: {key}")
            if not cells[1].isdigit() or int(cells[1]) != LINES[key]:
                raise ValueError(f"Unexpected pinned L5 line: {key}")
            found[section][key] = {"line": number, "proposal": cells[2]}
        else:
            if key not in EDGES:
                raise ValueError(f"Unexpected edge key: {key}")
            found[section][key] = number
    if fence:
        raise ValueError("Unclosed code fence")
    for name, expected in (("findings", FINDINGS), ("l5", set(L5)), ("edges", EDGES)):
        if set(found[name]) != expected:
            raise ValueError(f"{name} key set mismatch; missing={sorted(expected-set(found[name]))}")
    if seen_sections != set(HEADERS.values()):
        raise ValueError("Required section missing")
    return {
        "schema": "atlas-d2-annex-key-check/1", "status": "SESSION_STRUCTURAL_ONLY",
        "annex_sha256": hashlib.sha256(data).hexdigest(),
        "counts": {"draft_treatment_rows": len(found["findings"]),
                   "l5_proposal_rows": len(found["l5"]), "selected_edge_rows": len(found["edges"]),
                   "physical_l5_rows": len(set(LINES.values())),
                   "l5_proposals": dict(sorted(Counter(L5.values()).items()))},
        "row_locators": found,
        "source_identity_and_semantic_coverage": "NOT_TESTED",
        "g0_full_corpus_inventory": "NOT_EXECUTED_BY_THIS_TOOL",
        "independent_acceptances": 0, "ready_for_receiving_review": False,
    }


def fixture() -> bytes:
    parts = ["[SESSION] / NONCANONICAL; DRAFT_TREATMENT; NOT READY FOR INDEPENDENT RECEIVING REVIEW"]
    for header, kind in HEADERS.items():
        parts.append(header)
        if kind == "findings":
            parts += [f"| {key} | AC | proposed | pending |" for key in sorted(FINDINGS)]
        elif kind == "l5":
            parts += [f"| {key} | {LINES[key]} | {value} | pending |"
                      for i, (key, value) in enumerate(L5.items())]
        else:
            parts += [f"| {key} | consumer | scope | pending |" for key in sorted(EDGES)]
    return ("\n".join(parts) + "\n").encode()


def self_test() -> None:
    base = fixture()
    def rejects(data: bytes) -> None:
        try:
            check(data)
        except (ValueError, UnicodeError):
            return
        raise AssertionError("Invalid fixture accepted")
    tests: list[tuple[str, Callable[[], Any]]] = [
        ("complete_fixture", lambda: check(base)),
        ("missing_finding", lambda: rejects(base.replace(b"| A-DYAD-01 | AC | proposed | pending |\n", b""))),
        ("duplicate_finding", lambda: rejects(base.replace(b"| A-DYAD-01 |", b"| A-DYAD-02 |"))),
        ("unknown_finding", lambda: rejects(base.replace(b"A-DYAD-01", b"A-DYAD-99"))),
        ("unknown_route", lambda: rejects(base.replace(b"| AC |", b"| ADOPT |", 1))),
        ("wrong_l5_disposition", lambda: rejects(base.replace(b"| DYAD.X4 | 589 | RETIRE", b"| DYAD.X4 | 589 | KEEP"))),
        ("wrong_l5_line", lambda: rejects(base.replace(b"| DYAD.X4 | 589", b"| DYAD.X4 | 999"))),
        ("missing_edge", lambda: rejects(base.replace(b"| E01 | consumer | scope | pending |\n", b""))),
        ("duplicate_edge", lambda: rejects(base.replace(b"| E01 |", b"| E02 |"))),
        ("missing_boundary", lambda: rejects(base.replace(b"NOT READY FOR INDEPENDENT RECEIVING REVIEW", b"READY"))),
        ("utf8_rejected", lambda: rejects(base + b"\xff")),
        ("unclosed_fence", lambda: rejects(base + b"```\n")),
        ("fenced_rows_ignored", lambda: check(base + b"```md\n| E01 | fake | fake | fake |\n```\n")),
        ("repeated_section", lambda: rejects(base + b"## 2. Draft treatment register\n")),
        ("missing_shared_row_key", lambda: rejects(base.replace(b"| DYAD.X10 | 575 | REWORD | pending |\n", b""))),
        ("misplaced_finding", lambda: rejects(base.replace(b"| A-DYAD-01 | AC | proposed | pending |\n", b"")+b"| A-DYAD-01 | AC | proposed | pending |\n")),
        ("unknown_l5_key", lambda: rejects(base.replace(b"DYAD.X10 |", b"DZT.Q999 |"))),
        ("malformed_row", lambda: rejects(base.replace(b"| A-DYAD-01 | AC | proposed | pending |", b"| A-DYAD-01 | AC | pending |"))),
    ]
    for name, test in tests:
        test()
        print(f"PASS {name}")
    print(f"SELF_TESTS {len(tests)}/{len(tests)} PASS (synthetic only)")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--annex", type=Path)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    try:
        if args.self_test:
            self_test()
        if args.annex:
            print(json.dumps(check(args.annex.read_bytes()), ensure_ascii=False, indent=2))
        if not args.self_test and args.annex is None:
            parser.error("supply --annex and/or --self-test")
    except (ValueError, UnicodeError, OSError, AssertionError) as exc:
        print(f"D2 CHECK NOT PASSED: {exc}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
