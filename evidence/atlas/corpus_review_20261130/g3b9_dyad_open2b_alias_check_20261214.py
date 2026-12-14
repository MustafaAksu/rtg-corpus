"""Frozen Atlas L556 alias regression. Run from the draft repository root."""
from collections import Counter
from pathlib import Path
import json
import re

ALIAS = "DYAD-OPEN-BREAKOUT-PHASE"
TARGET = "DYAD-OPEN-PHASE-MATCH"
RID = r"DYAD-OPEN-[A-Z0-9-]+"
LINK = ALIAS + " (OPEN 2B) ≡ alias of " + TARGET + " (OPEN 5)"

def verify(owner, line):
    def require(ok, label):
        if not ok:
            raise ValueError(label)
    heads = list(re.finditer(r"(?m)^\*\*OPEN ([^ ]+) .*?\[RID: (" + RID + r")\]", owner))
    raw = re.findall(RID, line)
    require(line.count(LINK) == 1, "alias link")
    require(raw.count(ALIAS) == 1 and raw.count(TARGET) == 2, "multiplicity")
    require(TARGET + " (OPEN 5) full Π" in line, "target subrecord")
    require(len(raw) == 11 and len(set(raw)) == 10, "inventory")
    status = {}
    for rid in set(raw):
        hits = [h for h in heads if h[2] == rid]
        require(len(hits) == 1, "owner declaration")
        h = hits[0]
        block = owner[h.end():].split("---", 1)[0]
        match = re.search(r"(?m)^Status: (ACTIVE|PARTIAL|ALIAS)\b", block)
        require(match, "status")
        status[rid] = match[1]
        if rid == ALIAS:
            require(h[1] == "2B" and "ALIAS of OPEN 5" in block and
                    "resolves to OPEN 5 (`"+TARGET+"`)" in block and
                    "not counted as a separate open item" in block, "owner alias")
        if rid == TARGET:
            require(h[1] == "5" and status[rid] == "ACTIVE" and
                    "remains `[OPEN]`" in block, "owner target")
    require(Counter(status.values()) == Counter(ACTIVE=7, PARTIAL=2, ALIAS=1), "status partition")
    resolved = {TARGET if rid == ALIAS else rid for rid in raw}
    require(len(resolved) == 9 and ALIAS not in resolved, "resolution")
    return dict(mentions=len(raw), distinct=len(status), resolved=len(resolved),
                by_status=dict(sorted(Counter(status.values()).items())), alias_increment=0)

if __name__ == "__main__":
    owner = Path("dsn/RTG_DYADIC_OSCILLATOR_DSN.md").read_text(encoding="utf-8")
    line = Path("atlas/RTG_STATE_ATLAS.md").read_text(encoding="utf-8").splitlines()[555]
    result = verify(owner, line)
    cases = [
        (owner, line.replace(LINK, TARGET), "alias link"),
        (owner, line.replace("alias of "+TARGET, "alias of "+ALIAS), "alias link"),
        (owner, line.replace(TARGET+" (OPEN 5) full", TARGET+" (OPEN 6) full"), "target subrecord"),
        (owner.replace("resolves to OPEN 5", "resolves to OPEN 2A"), line, "owner alias"),
        (owner.replace("[RID: "+TARGET+"]", "[RID: DYAD-OPEN-MISSING]"), line, "owner declaration"),
        (owner.replace("Status: ACTIVE  \nCurrent state: Leading-order", "Status: PARTIAL  \nCurrent state: Leading-order"), line, "owner target"),
        (owner, line+" "+ALIAS, "multiplicity"),
    ]
    for source, row, expected in cases:
        try:
            verify(source, row)
        except ValueError as exc:
            if str(exc) != expected:
                raise
        else:
            raise ArithmeticError(expected)
    print(json.dumps(dict(result, negative_controls_rejected=len(cases)), sort_keys=True))
