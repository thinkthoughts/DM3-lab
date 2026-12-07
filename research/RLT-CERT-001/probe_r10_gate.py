#!/usr/bin/env python3
"""Read-only adversarial probe of the exact R10 checker from verified CI evidence."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile

PINS = {
    "final-evidence.zip": "1d6efeffea3b1d8e4b836e1e4224eb3c7fc562d6074d4bfcd0603033205c5996",
    "final-receipt.zip": "0a5f850bab47aa517ec4e2d4a44b085d11dad9fb8e7f629192e14b33405aa816",
}
TARGET = "F8Final.euler_1747_unconditional"
GOOD = "'" + TARGET + "' depends on axioms: [propext, Classical.choice, Quot.sound]"
BAD = "'" + TARGET + "' depends on axioms: [propext, sorryAx]"

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("evidence_dir", type=Path)
    parser.add_argument("--candidate", type=Path, help="Evaluate a candidate checker instead of the archived original")
    args = parser.parse_args()
    for name, digest in PINS.items():
        data = (args.evidence_dir / name).read_bytes()
        if hashlib.sha256(data).hexdigest() != digest:
            raise SystemExit("Archive identity mismatch: " + name)
    with zipfile.ZipFile(args.evidence_dir / "final-evidence.zip") as z:
        checker = z.read("f8u_verify_gate.py")
        final = z.read("F8Final.out").decode("utf-8")
    with zipfile.ZipFile(args.evidence_dir / "final-receipt.zip") as z:
        verify = z.read("F8Verify.out").decode("utf-8")
    if args.candidate is not None:
        checker = args.candidate.read_bytes()
    conflict = "'" + TARGET + "' depends on axioms: [propext, Unauthorized.test]"
    if final.count(GOOD) != 1:
        raise SystemExit("Unexpected baseline report")
    cases = [
        ("original-final", "final", final, 0),
        ("original-verify", "verify", verify, 0),
        ("missing-target", "final", final.replace(GOOD, ""), 1),
        ("unauthorized-axiom", "final", final.replace(GOOD, BAD), 1),
        ("duplicate-identical", "final", final + "\n" + GOOD + "\n", 1),
        ("duplicate-conflicting-after", "final", final + "\n" + BAD + "\n", 1),
        ("duplicate-conflicting-before", "final", final.replace(GOOD, BAD+"\n"+GOOD), 1),
        ("conflict-without-sorry-after", "final", final + "\n" + conflict + "\n", 1),
        ("conflict-without-sorry-before", "final", final.replace(GOOD, conflict+"\n"+GOOD), 1),
        ("mixed-unanchored-after", "final", final + "\n" + "prefix " + conflict + "\n", 1),
        ("mixed-unanchored-before", "final", final.replace(GOOD, "prefix "+GOOD+"\n"+GOOD), 1),
        ("empty-list-entry", "final", final.replace(GOOD, GOOD.replace("propext,", "propext,,")), 1),
        ("duplicate-axiom-entry", "final", final.replace(GOOD, GOOD.replace("propext,", "propext, propext,")), 1),
        ("unanchored-report", "final", final.replace(GOOD, "untrusted prefix " + GOOD), 1),
        ("missing-control-A", "verify", "\n".join(l for l in verify.splitlines() if "F8V CONTROL A REJECTED" not in l), 1),
    ]
    results = []
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        (root / "checker.py").write_bytes(checker)
        for label, mode, log, expected in cases:
            (root / "input.log").write_text(log, encoding="utf-8")
            p = subprocess.run([sys.executable,"-I","-S","-B","-O",str(root/"checker.py"),mode,str(root/"input.log")],capture_output=True,text=True)
            results.append({"case":label,"expected_exit":expected,"observed_exit":p.returncode,"match":p.returncode==expected,"stdout":p.stdout.strip(),"stderr":p.stderr.strip()})
    print(json.dumps({"checker_sha256":hashlib.sha256(checker).hexdigest(),"cases":results,"matches":sum(r["match"] for r in results),"policy_mismatches":sum(not r["match"] for r in results),"acceptance":"PENDING"},indent=2))
    return 0 if all(r["match"] for r in results) else 1

if __name__ == "__main__":
    raise SystemExit(main())
