#!/usr/bin/env python3
"""Replay cross-project report checks from pinned Git blobs; seal local evidence."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

DM3 = "9d1b0f68d71731117c21610f62de21fb81640e73"
LG = "ef4a99aa58a9c7a94dca1befa6a72db6a81031de"
TOOLS = "ad0b61cc1c00001b3bc46222e9b74fa0f6e97ce4"
ROOT = "research/RLT-CERT-001/"
LGROOT = "research/lg-001/"
HIST = ["EDcert.good_of_sq_add_sq", "EDcert.chunk_sound", "EDcert.euler_finite_k",
        "EDcert.euler_1747_of_H31gt3_k", "EDb9k.euler_1747_of_hprime_k"]

def require(ok, msg):
    if not ok:
        raise RuntimeError(msg)

def blob(repo, pin, path):
    return subprocess.check_output(["git", "-C", str(repo), "show", pin + ":" + path])

def sha(data):
    return hashlib.sha256(data).hexdigest()

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("dm3_checkout", type=Path)
    p.add_argument("lg_checkout", type=Path)
    p.add_argument("output", type=Path)
    a = p.parse_args()
    out = a.output.resolve()
    out.mkdir(parents=True, exist_ok=False)
    def put(name, data):
        (out / name).write_bytes(data)
    sources = [
        (a.dm3_checkout, DM3, "euler/lean/agents/check_axioms.py", "check_axioms.py"),
        (a.dm3_checkout, DM3, "euler/lean/EulerLean/ED/logs/repro/axioms_EDcert_EDb9k.txt", "euler-historical.log"),
        (a.dm3_checkout, TOOLS, ROOT+"compare_axioms.py", "compare_axioms.py"),
        (a.dm3_checkout, TOOLS, ROOT+"test_compare_axioms.py", "test_compare_axioms.py"),
        (a.lg_checkout, LG, LGROOT+"supplement/audit-007c-manifest.json", "lg-manifest.json"),
        (a.lg_checkout, LG, LGROOT+"evidence/007g/fresh/Audit007C.log", "Audit007C.log"),
        (a.lg_checkout, LG, LGROOT+"evidence/007g/fresh/Audit007D.log", "Audit007D.log"),
        (a.lg_checkout, LG, LGROOT+"evidence/007g/SHA256SUMS", "lg-SHA256SUMS"),
    ]
    inventory = []
    for repo, pin, path, name in sources:
        data = blob(repo, pin, path)
        put(name, data)
        inventory.append({"commit":pin,"path":path,"file":name,"sha256":sha(data)})
    sums = (out/"lg-SHA256SUMS").read_bytes()
    require(sha(sums)=="e560859d560f39a11998d88dfee32ff316c4f1a3bc5e4a95c52e21ba67527ed9","LG seal digest mismatch")
    entries = {}
    for line in sums.decode().splitlines():
        digest, name = line.split(maxsplit=1)
        name = name.lstrip("*").removeprefix("./")
        require(name not in entries, "Duplicate LG seal path")
        entries[name]=digest
    for name in ("Audit007C.log","Audit007D.log"):
        require(entries.get("fresh/"+name)==sha((out/name).read_bytes()),"LG sealed input mismatch: "+name)
    targets=json.loads((out/"lg-manifest.json").read_text())["public_declarations"]
    records=[]
    def run(label, args, expected):
        argv=[sys.executable,"-I","-S","-B","-O"]+args
        r=subprocess.run(argv,cwd=out,capture_output=True)
        put(label+".stdout",r.stdout)
        put(label+".stderr",r.stderr)
        records.append({"label":label,"args":args,"expected_exit":expected,"exit":r.returncode})
        require(r.returncode==expected,label+" exit mismatch")
        return r.stdout
    run("euler-positive",["check_axioms.py","euler-historical.log"]+HIST,0)
    negative=json.loads(run("euler-negative",["check_axioms.py","euler-historical.log","EDb9.euler_1747_of_hprime"],1))
    require(negative["targets"][0]["error"]=="disallowed axioms: Euler1747.allOk_true._native.native_decide.ax_1_1","Wrong historical rejection reason")
    data=run("lg-dm3",["check_axioms.py","Audit007C.log"]+targets,0)
    put("lg-dm3-audit.json",data)
    result=json.loads(run("correspondence",["compare_axioms.py","lg-manifest.json","lg-dm3-audit.json","Audit007D.log"],0))
    require(result["status"]=="PASS" and result["exact_axiom_set_matches"]==149,"Correspondence mismatch")
    run("adversarial",["test_compare_axioms.py","lg-manifest.json","lg-dm3-audit.json","Audit007D.log"],0)
    require(b"Ran 19 tests" in (out/"adversarial.stderr").read_bytes(),"Test count mismatch")
    receipt={"schema":"rlt-cert-001e-v1","status":"SUPPORTED_EXECUTION_MATCH",
             "acceptance":"PENDING","scope":"recorded axiom evidence correspondence",
             "limitations":["No new Lean execution","No independent Euler kernel replay","Hashes establish byte identity, not authenticity or external acceptance"],
             "python":sys.version,"inputs":inventory,"executions":records,"correspondence":result}
    put("receipt.json",(json.dumps(receipt,indent=2,sort_keys=True)+"\n").encode())
    sums="".join(sha(f.read_bytes())+"  "+f.name+"\n" for f in sorted(out.iterdir()) if f.is_file())
    put("SHA256SUMS",sums.encode())
    print(json.dumps({"status":receipt["status"],"acceptance":"PENDING","files":len(sums.splitlines()),"manifest_sha256":sha(sums.encode())}))
    return 0

if __name__=="__main__":
    raise SystemExit(main())
