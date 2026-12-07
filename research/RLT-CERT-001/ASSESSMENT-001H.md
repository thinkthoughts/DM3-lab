# RLT-CERT-001H — R10 axiom report parser assessment

2026-12-07. External acceptance PENDING.

Upstream CI run: https://github.com/TOTOGT/DM3-lab/actions/runs/47867017691
Base: 46c6cae37e560ddeb5f666eb1a7a27baafd91767
Candidate: 8508c34bc6cf5a483b677461205cec43e313fc78
Comparative probe: df2607af825c14415e02064eaa05af28c0b677d3

## Observed operator replay

On the RLT VPS, the archived original checker accepted both original CI records but matched only 8/13 proposed strict-policy cases. The candidate matched 13/13, exit 0. Its separate unit suite passed 15/15, and both genuine CI records passed. The recorded verification timing was preserved at 426 ms (historical log value, not new Lean timing).

The five baseline policy mismatches are identical duplicate report, conflicting duplicate after a valid report without the global sorry trigger, empty list entry, repeated axiom name, and unanchored report.

## Source scope

The upstream branch f8-unconditional-euler-ci was independently observed at the base above on December 7. The candidate is two commits ahead and modifies only .github/scripts/f8u_verify_gate.py (17 additions, 3 deletions) and adds .github/scripts/test_f8u_verify_gate.py (66 additions). No mathematical source changes.

## Limitations

This is a report-parser assessment, not a new Lean execution or a proof invalidation. Strict parsing is a proposed policy. The tested cases do not establish robustness against arbitrary fabricated logs. In particular the parser counts anchored recognized report starts; mixed anchored and unanchored records, marker spoofing, and broader log grammar are outside the tested scope. Raw comparative JSON publication and review remain pending. No upstream pull request submitted yet.

## Final comparative replay (supersedes candidate scope above, preserves earlier observations)

Final candidate: 35f0f82753f293e545d60ae0d3ea0f7a1405b372
Final probe: 5b3598655c32ef63877191be9a7c97af1572e68a

Operator-reported VPS results: 17/17 unit tests, original checker 8/15 (7 policy mismatches), candidate 15/15 (0 policy mismatches), candidate exit 0. The two added cases address mixed anchored and unanchored target report occurrences in either order. Both genuine CI records are included in the comparative suite.

GitHub comparison independently confirmed on December 7: upstream base unchanged; candidate four commits ahead, zero behind, two Python files only, 89 insertions and 3 deletions. The prior mixed-report limitation is addressed for the tested variants. Arbitrary log fabrication, marker spoofing and other untested grammar variants remain outside this assessment. No new Lean execution. External acceptance PENDING; raw JSON sealing/publication pending.
