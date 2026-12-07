# RLT-CERT-001 — Cross-project certification assessment

Proposed collaboration; independent RLT assessment, not upstream acceptance. December 7, 2026.

## Exact inputs

- DM3-lab source and validator: `9d1b0f68d71731117c21610f62de21fb81640e73`, `euler/lean/agents/check_axioms.py`.
- RLT-LG publication: `ef4a99aa58a9c7a94dca1befa6a72db6a81031de`, `research/lg-001/evidence/007g/fresh/Audit007C.log` and `research/lg-001/supplement/audit-007c-manifest.json`.
- RLT evidence manifest SHA-256: `e560859d560f39a11998d88dfee32ff316c4f1a3bc5e4a95c52e21ba67527ed9`.
- Policy: propext, Classical.choice, Quot.sound.

## Operator-reported VPS results

| Test | Expected | Observed |
|---|---|---|
| Five EDcert/EDb9k declarations in committed historical report | exit 0 | exit 0 |
| EDb9.euler_1747_of_hprime in same report | exit 1 | exit 1; disallowed Euler1747.allOk_true._native.native_decide.ax_1_1 |
| Four selected LG theorem reports | exit 0 | exit 0 |
| RltLg.Valid | empty axiom set, accepted | accepted, empty axiom set |
| All 149 independently registered LG public targets | exit 0, 149 accepted | exit 0, 149 accepted |

## Interpretation

The unmodified DM3-lab checker processed the RLT report format against the pre-existing RLT manifest. This establishes cross-project report-validator compatibility for the tested evidence. It does not establish completeness of every environment declaration, authenticity of the input logs, independent Euler kernel execution, or mathematical statement fidelity. Extra reports are not rejected by the target-specific checker; inventory equality requires a separate gate. Historical native computation rejection is expected and is not a defect in the current Euler theorem.

## Next gates

Compare each target's actual axiom set against the separately published LG environment census; exercise missing, duplicate and malformed records; publish a sealed cross-project receipt. Separately obtain Euler CI receipts and assess checkpoint provenance before any resource-intensive replay.

Acceptance: PENDING. No upstream mathematical changes.
