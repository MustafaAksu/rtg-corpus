#!/usr/bin/env python3
"""G0 replay with the sole original-key omission repaired; no source edits.

Uses the unchanged cross_domain_reconcile.py and its five pinned G0 inputs.
All original checker options and exit semantics are retained.
"""
import hashlib
from unittest.mock import patch
import cross_domain_reconcile as g0

SUPPLEMENT = 'records/atlas/ATLAS_CONSOLIDATION_G0_CORRECTION_20261204.md'
BLOB = 'b4efeb4d6fa76be48bdb80487f1cb80d5c72e9c9'
original_package = g0.package


def supplemental_row(data):
    rows = []
    for n, raw, text in g0.visible_lines(data):
        if g0.KEY.match(text):
            if not text.rstrip().endswith('|'):
                raise ValueError('unterminated supplemental row')
            rows.append({'key': g0.KEY.match(text)[1], 'source': SUPPLEMENT,
                         'line': n, 'row_sha256': hashlib.sha256(raw).hexdigest()})
    if [r['key'] for r in rows] != ['A-DZT-18']:
        raise ValueError('unexpected supplemental finding catalogue')
    return rows[0]


def corrected_package(root):
    p = original_package(root)
    path = root / SUPPLEMENT
    if path.is_symlink():
        raise ValueError('symlink supplement')
    data = path.read_bytes()
    identity = g0.verify(data, BLOB)
    row = supplemental_row(data)
    joined = p['treatments'] + [row]
    keys = g0.unique(joined, 'corrected treatment')
    if {k for k in keys if k.startswith('A-DZT-')} != {f'A-DZT-{n:02d}' for n in range(1, 19)}:
        raise ValueError('DZT key inventory mismatch')
    p['inputs'].append({'path': SUPPLEMENT, **identity})
    p['treatments'] = joined
    return p


if __name__ == '__main__':
    with patch.object(g0, 'package', corrected_package):
        raise SystemExit(g0.main())
