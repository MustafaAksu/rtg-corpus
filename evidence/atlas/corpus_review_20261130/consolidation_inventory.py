#!/usr/bin/env python3
"""Read-only inventory of pinned Atlas audit inputs; not a scientific checker.

Default: print a JSON inventory from a local rtg-corpus Git object database.
--self-test: exercise synthetic fixtures only. No fetching, edits or adoption.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
import unittest
from typing import Any

AUDIT_COMMIT = "42576ced6c0cb385e4738392e9a64465644c1cec"
SOURCES = {
    "audit": (AUDIT_COMMIT, "records/atlas/ATLAS_CORPUS_REVIEW_20261130.md", "76d88a7ff987bd94018acecc03cef7434e7d1866"),
    "self_review": (AUDIT_COMMIT, "records/atlas/ATLAS_SELF_REVIEW_20261202.md", "be0df17dcf8fa5d1006a140c12548f36af8afbf6"),
    "manifest": (AUDIT_COMMIT, "evidence/atlas/corpus_review_20261130/source_manifest.json", "7e0775ed7c09acee25ab60fb7cfe7591d071769e"),
    "atlas": ("atlas-v0.15", "atlas/RTG_STATE_ATLAS.md", "76755bc1f9f29d38277dd8bcc8d0ceb48b7b96cb"),
    "method": ("atlas-method-v0.3", "atlas/RTG_STATE_ATLAS_METHOD.md", "3de0961c09de0f4689e6fff826c1255b3401ced9"),
}
FIRST_BATCH = {f"A-METH-{n:02d}" for n in range(1, 13)} | {f"A-ATLAS-{n:02d}" for n in range(1, 7)}
ROW = re.compile(r"^\|\s*(A-([A-Z0-9]+)-(\d{2,}))\s*\|")
L5 = re.compile(r"^### (D(?:[1-6]|4a|4b))\.L5\b")
HEADLINE = re.compile(r"^(H\d+)\s")
ANCHORS = {
    "A-ATLAS-01": "~ ≡ programme κ-family (κ≡γ, D4a)",
    "A-ATLAS-02": "a=1/6−i√3/9, β*=2√3/9 = raw p and −q",
    "A-ATLAS-03": "⇒ every RER/ER-2B K3 record lives in GEN F₁ = raw κ=1 (A1) (L5 F2)",
}


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def git_blob(data: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(data)).encode("ascii") + b"\0" + data).hexdigest()


def verify_blob(data: bytes, expected: str) -> None:
    actual = git_blob(data)
    if actual != expected:
        raise ValueError(f"Blob mismatch: expected {expected}; observed {actual}")
    data.decode("utf-8", errors="strict")


def read_git(repo: Path, ref: str, path: str, expected: str) -> bytes:
    result = subprocess.run(["git", "-C", str(repo), "show", f"{ref}:{path}"],
                            capture_output=True, check=False, timeout=30)
    if result.returncode:
        raise ValueError(f"Cannot read {ref}:{path}: {result.stderr.decode('utf-8', 'replace').strip()}")
    verify_blob(result.stdout, expected)
    return result.stdout


def finding_rows(data: bytes, source: str, expected_count: int) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    seen: set[str] = set()
    groups: dict[str, list[int]] = {}
    fence: str | None = None
    for number, raw in enumerate(data.splitlines(keepends=True), 1):
        text = raw.decode("utf-8", errors="strict").rstrip("\r\n")
        stripped = text.lstrip()
        if stripped.startswith(("```", "~~~")):
            token = stripped[:3]
            if fence is None:
                fence = token
            elif token == fence:
                fence = None
            continue
        if fence is not None:
            continue
        match = ROW.match(text)
        if not match:
            if re.match(r"^\|\s*A-[A-Z0-9]+-", text):
                raise ValueError(f"Unparsed apparent finding at {source}:{number}")
            continue
        key, group, serial = match.groups()
        if key in seen:
            raise ValueError(f"Duplicate finding: {key}")
        seen.add(key)
        groups.setdefault(group, []).append(int(serial))
        rows.append({"key": key, "source": source, "line": number,
                     "row_sha256_including_line_ending": digest(raw),
                     "consolidation_state": "DRAFT_TREATMENT" if key in FIRST_BATCH else "NOT_RECONCILED",
                     "independent_review": "PENDING", "owner_decision": "NOT_ASSERTED"})
    if fence is not None:
        raise ValueError(f"Unterminated code fence in {source}")
    if len(rows) != expected_count:
        raise ValueError(f"{source}: expected {expected_count} finding rows; found {len(rows)}")
    for group, serials in groups.items():
        if sorted(serials) != list(range(1, max(serials) + 1)):
            raise ValueError(f"Non-contiguous serials in {group}")
    return rows


def diagnostic_rows(data: bytes) -> list[dict[str, Any]]:
    """Inventory physical L5 rows and headlines, not resolved diagnostic keys."""
    out: list[dict[str, Any]] = []
    domain: str | None = None
    fence: str | None = None
    for number, raw in enumerate(data.splitlines(keepends=True), 1):
        text = raw.decode("utf-8", errors="strict").rstrip("\r\n")
        stripped = text.lstrip()
        if stripped.startswith(("```", "~~~")):
            token = stripped[:3]
            if fence is None:
                fence = token
            elif fence == token:
                fence = None
            continue
        if fence is not None:
            continue
        section = L5.match(text)
        if section:
            domain = section.group(1)
            continue
        if text.startswith("## ") or text.startswith("### "):
            domain = None
        head = HEADLINE.match(text)
        if head:
            kind, label = "HEADLINE", head.group(1)
        elif domain and text.strip() and text.strip() != "---" and not text.startswith("*END"):
            kind, label = "L5_PHYSICAL_ROW", text.split()[0]
        else:
            continue
        out.append({"kind": kind, "domain": domain, "line": number, "leading_token": label,
                    "row_sha256_including_line_ending": digest(raw),
                    "key_resolution": "PENDING_MANUAL_SPLIT_AND_ALIAS_CHECK",
                    "disposition": "NOT_RECONCILED"})
    return out


def check_first_batch(rows: list[dict[str, Any]]) -> None:
    keys = [row["key"] for row in rows]
    if len(set(keys)) != len(keys):
        raise ValueError("Cross-source duplicate finding")
    if not FIRST_BATCH.issubset(keys):
        raise ValueError("First-batch key missing from pinned source rows")


def check_anchors(atlas: bytes) -> dict[str, int]:
    text = atlas.decode("utf-8", errors="strict")
    counts = {key: text.count(anchor) for key, anchor in ANCHORS.items()}
    if any(count != 1 for count in counts.values()):
        raise ValueError(f"Exact anchor cardinality differs from one: {counts}")
    return counts


def inventory(repo: Path) -> dict[str, Any]:
    payloads: dict[str, bytes] = {}
    identities: dict[str, Any] = {}
    for key, (ref, path, expected) in SOURCES.items():
        data = read_git(repo, ref, path, expected)
        payloads[key] = data
        identities[key] = {"ref": ref, "path": path, "blob": expected,
                           "sha256": digest(data), "bytes": len(data), "lf_count": data.count(b"\n")}
    json.loads(payloads["manifest"].decode("utf-8"))
    rows = finding_rows(payloads["audit"], "audit", 348) + finding_rows(payloads["self_review"], "self_review", 6)
    check_first_batch(rows)
    return {"schema": "atlas-consolidation-inventory/1", "status": "SESSION_NONCANONICAL",
            "scope": "Pinned identity and row accounting only; no semantic coverage or proof verdict.",
            "source_identities": identities,
            "counts": {"finding_rows": len(rows), "first_batch_draft_treatments": len(FIRST_BATCH),
                       "not_reconciled": len(rows) - len(FIRST_BATCH)},
            "findings": rows, "diagnostic_physical_rows": diagnostic_rows(payloads["atlas"]),
            "three_anchor_cardinalities": check_anchors(payloads["atlas"]),
            "semantic_coverage": "NOT_ASSESSED_BY_THIS_TOOL", "ready_for_receiving_review": False}


class InventoryTests(unittest.TestCase):
    def test_hash_known_empty(self):
        self.assertEqual(git_blob(b""), "e69de29bb2d1d6434b8b29ae775ad8c2e48c5391")
    def test_blob_mismatch(self):
        with self.assertRaises(ValueError):
            verify_blob(b"changed", git_blob(b"original"))
    def test_utf8_rejected(self):
        with self.assertRaises(UnicodeDecodeError):
            verify_blob(b"\xff", git_blob(b"\xff"))
    def test_findings_not_references(self):
        data = b"A-X-01 is a reference\n| A-X-01 | actual row |\n"
        self.assertEqual(finding_rows(data, "fixture", 1)[0]["line"], 2)
    def test_duplicate_rejected(self):
        with self.assertRaises(ValueError):
            finding_rows(b"| A-X-01 | x |\n| A-X-01 | y |\n", "fixture", 2)
    def test_count_rejected(self):
        with self.assertRaises(ValueError):
            finding_rows(b"| A-X-01 | x |\n", "fixture", 2)
    def test_gap_rejected(self):
        with self.assertRaises(ValueError):
            finding_rows(b"| A-X-01 | x |\n| A-X-03 | y |\n", "fixture", 2)
    def test_fenced_example_excluded(self):
        data = b"```md\n| A-X-99 | fake |\n```\n| A-X-01 | real |\n"
        self.assertEqual(finding_rows(data, "fixture", 1)[0]["key"], "A-X-01")
    def test_unclosed_fence_rejected(self):
        with self.assertRaises(ValueError):
            finding_rows(b"```\n", "fixture", 0)
    def test_malformed_row_rejected(self):
        with self.assertRaises(ValueError):
            finding_rows(b"| A-X-broken | text |\n", "fixture", 0)
    def test_raw_line_hash(self):
        raw = "| A-X-01 | β |\r\n".encode("utf-8")
        self.assertEqual(finding_rows(raw, "fixture", 1)[0]["row_sha256_including_line_ending"], digest(raw))
    def test_l5_boundaries_and_joint_keys(self):
        raw = b"H4 D-RID\n### D4a.L5 DIAGNOSTICS\nF1 + F2 text\n---\n## D4b NEXT\nF3 outside\n"
        out = diagnostic_rows(raw)
        self.assertEqual([x["kind"] for x in out], ["HEADLINE", "L5_PHYSICAL_ROW"])
        self.assertEqual(out[1]["domain"], "D4a")
        self.assertEqual(out[1]["key_resolution"], "PENDING_MANUAL_SPLIT_AND_ALIAS_CHECK")
    def test_first_batch_missing_rejected(self):
        with self.assertRaises(ValueError):
            check_first_batch([])
    def test_cross_source_duplicate_rejected(self):
        rows = [{"key": key} for key in FIRST_BATCH]
        rows.append(rows[0])
        with self.assertRaises(ValueError):
            check_first_batch(rows)
    def test_anchor_cardinality(self):
        raw = "\n".join(ANCHORS.values()).encode("utf-8")
        self.assertTrue(all(v == 1 for v in check_anchors(raw).values()))
        with self.assertRaises(ValueError):
            check_anchors(raw + raw)
        with self.assertRaises(ValueError):
            check_anchors(b"")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path("."))
    parser.add_argument("--self-test", action="store_true", help="Synthetic fixtures only, not corpus execution")
    args = parser.parse_args()
    if args.self_test:
        result = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(InventoryTests))
        return 0 if result.wasSuccessful() else 1
    try:
        report = inventory(args.repo)
    except (ValueError, UnicodeError, OSError, subprocess.TimeoutExpired) as exc:
        print(f"INVENTORY NOT PRODUCED: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
