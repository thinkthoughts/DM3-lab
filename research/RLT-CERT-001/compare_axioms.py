#!/usr/bin/env python3
"""Compare DM3 target reports with the registered LG environment census."""
import argparse
import json
from pathlib import Path

ALLOWED = {"propext", "Classical.choice", "Quot.sound"}
OWNERS = {"Correspondence":35,"IdealRows":31,"PartitionLists":40,"Peeling":50,
          "Recursion":51,"ShiftedWindow":94,"StatementCoverage":37,"TwoValue":35}

def require(condition, message):
    if not condition:
        raise ValueError(message)

def unique_object(pairs):
    result = {}
    for k,v in pairs:
        require(k not in result, "Duplicate JSON key: "+k)
        result[k] = v
    return result

def load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"), object_pairs_hook=unique_object)

def axiom_set(values):
    require(isinstance(values,list) and all(isinstance(x,str) for x in values), "Invalid axiom list")
    require(len(values)==len(set(values)), "Duplicate axiom")
    require(set(values)<=ALLOWED, "Disallowed axiom: "+str(values))
    return set(values)

def compare(manifest, report, census):
    targets = manifest["public_declarations"]
    require(isinstance(targets,list) and len(targets)==149 and all(isinstance(x,str) and x for x in targets) and len(set(targets))==149, "Invalid registered target inventory")
    require(manifest["candidate_commit"]=="176e91e6a9bdfef516439966e49e882186cc7b49", "Candidate mismatch")
    require(axiom_set(manifest["allowed_axioms"])==ALLOWED, "Manifest policy mismatch")
    require(report["ok"] is True and axiom_set(report["allowed_axioms"])==ALLOWED, "DM3 report policy or status mismatch")
    parsed = {}
    for row in report["targets"]:
        name=row["name"]
        require(isinstance(name,str) and name not in parsed, "Duplicate or invalid DM3 target")
        require(row["ok"] is True and row["error"] is None, "Rejected target: "+name)
        parsed[name]=axiom_set(row["axioms"])
    require(set(parsed)==set(targets), "DM3 target inventory mismatch")
    env={}
    counts={}
    totals=[]
    for line in census.splitlines():
        fields=line.split("\t")
        if fields[0]=="LG007D_TOTAL":
            require(len(fields)==2,"Malformed total")
            totals.append(int(fields[1]))
        elif fields[0]=="LG007D":
            require(len(fields)==4,"Malformed census record")
            _,owner,name,axioms=fields
            require(owner in OWNERS and name and name not in env,"Invalid owner or duplicate declaration: "+name)
            env[name]=axiom_set(axioms.split(",") if axioms else [])
            counts[owner]=counts.get(owner,0)+1
        else:
            require(not line.strip(),"Unexpected census line: "+line)
    require(totals==[373] and len(env)==373 and counts==OWNERS,"Environment census inventory mismatch")
    require(set(targets)<=set(env),"Missing registered declaration in census")
    mismatches=[{"name":n,"dm3":sorted(parsed[n]),"lg":sorted(env[n])} for n in targets if parsed[n]!=env[n]]
    require(not mismatches,"Axiom-set mismatches: "+json.dumps(mismatches))
    return {"status":"PASS","public_targets":149,"exact_axiom_set_matches":149,
            "environment_declarations":373,"additional_environment_declarations":224,
            "axiom_policy":"PASS","by_module":counts,"acceptance":"PENDING"}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("manifest")
    p.add_argument("dm3_report")
    p.add_argument("lg_census")
    a=p.parse_args()
    try:
        result=compare(load(a.manifest),load(a.dm3_report),Path(a.lg_census).read_text(encoding="utf-8"))
    except (ValueError,KeyError,TypeError,OSError) as e:
        print(json.dumps({"status":"FAIL","error":str(e)}))
        return 1
    print(json.dumps(result,indent=2,sort_keys=True))
    return 0

if __name__=="__main__":
    raise SystemExit(main())
