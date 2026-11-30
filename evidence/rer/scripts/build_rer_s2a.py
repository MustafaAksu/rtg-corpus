"""Replay the exact Stage-1 content transform; not a Phase A semantic check."""
import argparse, copy, hashlib, json, re, subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
def sha(b): return hashlib.sha256(b).hexdigest()
def require(ok, msg):
    if not ok: raise ValueError(msg)
def build(raw, plan):
    require(sha(raw)==plan["input_sha256"],"input digest")
    require(raw.endswith(b"\n") and b"\r" not in raw,"line endings")
    lines=raw[:-1].split(b"\n")
    edits={}
    for e in plan["edits"]:
        i=e["line"]-1
        require(0<=i<len(lines) and i not in edits,"line index/overlap")
        require(sha(lines[i]+b"\n")==e["before_sha256"],"span digest")
        after=e["replacement"].encode("utf-8")
        require(after.endswith(b"\n"),"replacement ending")
        edits[i]=after
    result=b"".join(edits.get(i,line+b"\n") for i,line in enumerate(lines))
    require(sha(result)==plan["output_sha256"],"output digest")
    return result
def validate(raw, out, p):
    a,b=raw.decode(),out.decode()
    rec=lambda s:[k for k in re.findall(r"^### (RER-[A-Z0-9-]+) —",s,re.M) if not re.fullmatch(r"RER-G(?:7|8|9|10)",k)]
    leg=lambda s:re.findall(r"^\| \x60(RER-[A-Z]\d\d)\x60 \|",s,re.M)
    gap=lambda s:re.findall(r"^### (RER-G(?:7|8|9|10)) —",s,re.M)
    anc=lambda s:re.findall(r'<a id="([^"]+)"></a>',s)
    meta=lambda s:[v.split("**Registry/owner adoption:**")[0] for v in s.split("\n") if v.startswith("**Primary grade:**")]
    require(rec(a)==rec(b)==p["record_keys"] and len(rec(b))==20,"record keys")
    require(leg(a)==leg(b)==p["legacy_keys"] and len(leg(b))==16,"legacy keys")
    require(gap(a)==gap(b)==p["gap_keys"] and len(gap(b))==4,"gap keys")
    require(anc(a)==anc(b) and meta(a)==meta(b),"anchors/grade/exactness/task")
    require(b.count("**Registry/owner adoption:** REVIEWED_SCOPED")==20,"candidate metadata")
    s=set(b.split("\n"))
    require(all(v in s for v in a.split("\n") if v.startswith(("Source:","Reference:","Import/reference:"))),"reference preservation")
    require([i for i,v in enumerate(a.split("\n"),1) if v.startswith("[OPEN]") and v not in s]==p["expected_open_changes"],"OPEN delta")
    for k in rec(b):
        block=re.split(r"\n### |\n## 7\.",b.split("\n### "+k+" —",1)[1],maxsplit=1)[0]
        for field in ("Carrier","Observables","Constraints","Transformation law","Closure status","Memory"):
            rows=[v for v in block.split("\n") if v.startswith("| "+field+" |")]
            require(len(rows)==1 and rows[0].endswith(" |"),k+" "+field)
    require("DRAFT Stage 1" in b.split("\n")[0] and "NOT ADOPTED" in b.split("\n")[6],"draft boundary")
def main():
    q=argparse.ArgumentParser(description=__doc__)
    q.add_argument("--check",action="store_true")
    q.add_argument("--output",type=Path)
    args=q.parse_args()
    require(args.check or args.output,"choose --check or --output")
    p=json.loads((ROOT/"evidence/rer/v0.3/s2a_build_plan.json").read_bytes())
    raw=subprocess.check_output(["git","show",p["input_ref"]+":"+p["input_path"]],cwd=ROOT)
    out=build(raw,p); validate(raw,out,p)
    bad=copy.deepcopy(p); bad["edits"][0]["before_sha256"]="0"*64
    for name,data,plan in [("changed input",raw+b"\n",p),("changed span",raw,bad)]:
        try: build(data,plan)
        except ValueError: print("REJECTED:",name)
        else: raise ValueError("negative escaped "+name)
    if args.check: require((ROOT/p["input_path"]).read_bytes()==out,"checkout differs")
    if args.output:
        require(args.output.resolve()!=(ROOT/p["input_path"]).resolve(),"do not overwrite checkout")
        args.output.write_bytes(out)
    print("RER_S2A_BUILD_PASS",p["input_sha256"],p["output_sha256"])
    print("20 supplementary keys, 16 legacy keys, four gaps; grade/exactness/task and historical reference lines preserved")
    print("Phase A machine equivalence and layout checks NOT performed")
if __name__=="__main__": main()
