# RLT-CERT-001E — Sealed cross-project execution receipt

Operator-reported VPS execution, December 7, 2026.

- Generator commit: `5e370981fa7bf8a2ead615b768d46827c80ac981`.
- DM3 source pin: `9d1b0f68d71731117c21610f62de21fb81640e73`.
- LG publication pin: `ef4a99aa58a9c7a94dca1befa6a72db6a81031de`.
- Comparison and test implementation pin: `ad0b61cc1c00001b3bc46222e9b74fa0f6e97ce4`.
- Execution status: `SUPPORTED_EXECUTION_MATCH`.
- Acceptance: `PENDING`.
- Manifest SHA-256: `8d02432c6d71df814a4076b7d054b03340612d6da3bb15dadce2f7b351d81982`.

All five replay gates returned their expected exit codes. All 149 registered public declarations matched exactly in their reported axiom sets; the LG census contained 373 environment records. All 19 comparison tests passed (two positive, seventeen adversarial). The operator subsequently reported all 20 files passing `sha256sum -c SHA256SUMS` and the same manifest digest.

The receipt is currently local to the operator's VPS. This record registers the reported digest; it does not substitute for publication or independent retrieval of the raw receipt. The seal is byte-specific, and replay timing or Python-version metadata may change a regenerated receipt's digest without changing semantic results.

Scope: cross-project recorded-evidence validation and exact public declaration axiom-set correspondence. No new Lean kernel execution, independent Euler proof replay, or external acceptance is claimed. The additional 224 census declarations are checked for policy and inventory, not cross-parser correspondence. Hashes establish byte identity, not authenticity.

Next: publish the unmodified receipt directory and verify the published Git objects against the registered digest. Then propose the shared protocol for collaborative review.
