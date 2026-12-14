"""ATLAS SESSION G3-B9.11b.23. From repository root, Python 3 + SymPy."""
import ast
import hashlib
import json
import subprocess
import sys
import tempfile
import zipfile
from fractions import Fraction as Fr
from pathlib import Path

archive = Path("upload/dyad-sources/DYAD_RETURN_ENCLOSURE_P2B_v2_evidence.zip")
owner = Path("evidence/dyad/scripts/dyad_inbox_20261030_owner_checks.py")
root = "DYAD_RETURN_ENCLOSURE_P2B_v2"
checks = {}


def require(name, ok):
    checks[name] = bool(ok)
    if not ok:
        raise ValueError(name)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


require("archive", sha(archive) == "e4e2bab004d4e39b76920e486607acc34749037ae2638809a9c2117d548fdbe4")
require("owner", sha(owner) == "21aec87c555b8b68e0ea2e84833b13fae0f1a1a63f3b1c66959805e2791649e1")
# Run only the hash-pinned owner's d2_checks and sha functions. No IA or other inbox checks.
nodes = [n for n in ast.parse(owner.read_bytes()).body
         if isinstance(n, ast.FunctionDef) and n.name in ("sha", "d2_checks")]
ns = dict(Fr=Fr, json=json, hashlib=hashlib)
exec(compile(ast.Module(body=nodes, type_ignores=[]), str(owner), "exec"), ns)
rows = {}
runs = {}
with tempfile.TemporaryDirectory() as tmp, zipfile.ZipFile(archive) as z:
    require("zip_crc", z.testzip() is None)
    z.extractall(tmp)
    base = Path(tmp) / root
    cert = base / "outputs/certificate.json"
    require("certificate", sha(cert) == "d59b0ff68b4341debf5e8a7542bf3865b63dd63e36546952db95298c2bd5c6ce")
    for program, target, gate in [
        ("certify_sharpened", "certificate.json", "CERTIFICATE PASS 67 checks"),
        ("verify_independently", "independent_validation.json", "INDEPENDENT VALIDATOR PASS 73 checks"),
    ]:
        dest = base / "outputs" / target
        dest.unlink()  # isolated temporary copy only, require fresh output
        run = subprocess.run([sys.executable, "scripts/" + program + ".py"],
                             cwd=base, text=True, capture_output=True, check=True)
        require(program, gate in run.stdout.splitlines())
        require(target, dest.read_bytes() == z.read(root + "/outputs/" + target))
        runs[program] = [gate, sha(dest)]
    normal, _ = ns["d2_checks"](cert, None)
    negative, _ = ns["d2_checks"](cert, "C")
    require("O5", len(normal) == 3 and all(normal.values()))
    require("control_C", [k for k,v in negative.items() if not v] == ["O5_row_1/20_le_ceiling"])
    profiles = json.loads(cert.read_bytes())["profiles"]
    for name, den, c7, cd, old, display, sharp, derivative, prefix in [
        ("enlarged",20,100,1000,"85.07","85.0732","85.1","812.894","85.0731933471"),
        ("small",40,30,250,"27.60","27.6023","27.7","216.77","27.6022209836"),
    ]:
        p = profiles[name]
        v = Fr(p["value_rational_upper"])
        dv = Fr(p["derivative_rational_upper"])
        require(name+"_profile", Fr(p["radius"]) == Fr(1,den) and
                (Fr(p["C7_NF_vec"]),Fr(p["C6_NF_derivative"])) == (c7,cd))
        require(name+"_digits", Fr(prefix) <= v < Fr(prefix)+Fr(1,10**10))
        require(name+"_rounding", Fr(old) < v <= Fr(display) < Fr(sharp) < c7)
        require(name+"_NC2", v < Fr(old)+Fr(1,200))
        require(name+"_derivative", dv <= Fr(derivative) < cd)
        rows[name] = dict(radius=p["radius"], value=str(v), slack=str(Fr(sharp)-v),
                          legacy_control_slack=str(Fr(old)+Fr(1,200)-v))
    require("reject_swapped_small_ceiling", Fr(rows["enlarged"]["value"]) > Fr("27.7"))
print(json.dumps(dict(pass_count=len(checks), checks=checks, runs=runs, rows=rows), indent=2))
