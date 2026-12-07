# RLT-CERT-001F — Shared certification protocol v0.1

Discussion draft, 2026-12-07. Proposed by RLT for collaborative review with DM3-lab; not an agreed standard or an upstream endorsement.

## Scope

A certificate identifies a specific claim, a specific evidence set, an explicit policy, and the execution that evaluates that evidence. Neither the model used to generate mathematics nor the identity of its author substitutes for these objects.

## Independent gates

| Gate | Required evidence | Pass condition |
|---|---|---|
| CERT-01 Source identity | Repository, full commit, source file digests, mathematical specification identity | All registered identities match |
| CERT-02 Declaration inventory | Independently specified targets, elaborated environment inventory, module ownership, private/generated declarations where in scope | Exact coverage for the declared scope; missing or unexpected records rejected |
| CERT-03 Axiom dependencies | Per-declaration transitive axiom sets, explicit allowlist, extraction method | Every in-scope declaration satisfies policy; exact set equality where correspondence is claimed |
| CERT-04 Statement fidelity | Elaborated types, definitions, source statement mapping, reviewer notes | Quantifiers, domains, hypotheses and conclusions correspond; unresolved translations explicitly identified |
| CERT-05 Mathematical completeness | Dependency/obligation ledger with explicit boundaries | Every obligation required by the specified mathematical claim discharged; conditional results labeled conditional |
| CERT-06 Environment provenance | Toolchain, resolved dependency pins, build flags, platform, cache/checkpoint identities and trust assumptions | Registered environment and dependency provenance verified to the stated assurance level |
| CERT-07 Replay | Commands, exit codes, inputs, output records, operator/environment identity, expected negative controls | Required replay succeeds and correspondence criteria hold; replay class explicitly identified |
| CERT-08 Receipt | Immutable source references, file inventory, SHA-256 digests, gate results, limitations, review status | Exact published bytes independently retrievable and verified; semantic results reproducible under specified replay conditions |

## Status and trust

Each gate records PASS, FAIL, BLOCKED, NOT_RUN or NOT_APPLICABLE (with justification), scoped to named targets and evidence. No PASS propagates automatically to another gate. A conditional statement may be kernel accepted without discharging its hypotheses. A report parser may pass without a new kernel run. A sealed receipt may be internally consistent without authentic execution provenance. External acceptance is separately recorded as PENDING, ACCEPTED or REJECTED, with reviewer identity, scope and evidence.

Distinguish report-only replay, cached kernel/build replay, fresh target build with cached dependencies, full source rebuild and separately operated third-party replay. Do not describe one as another. Model-independent means the same specified gates and evidence policy apply regardless of generation model, not that model output is inherently trustworthy.

## Receipt minimum fields

Schema version; claim and scope; source/specification identities; input digests; tool identities; environment/dependency provenance; gate-specific policy, expected and observed results; execution commands and exits; replay class; limitations; file manifest digest; external review state. A receipt must not contain its own digest recursively. Publish the manifest digest in a separate immutable reference. Byte integrity and semantic reproducibility are distinct: timing and runtime metadata can differ across valid replays.

## Initial case studies

- LG: [sealed evidence](https://github.com/thinkthoughts/rlt/tree/ef4a99aa58a9c7a94dca1befa6a72db6a81031de/research/lg-001/evidence/007g). Scoped combinatorial result; geometry bridge remains outside established proof. Fresh target build used separately obtained pinned cached dependencies, not a full dependency source rebuild.
- Euler: [pinned upstream source](https://github.com/TOTOGT/DM3-lab/tree/9d1b0f68d71731117c21610f62de21fb81640e73). Final spectral composition and historical finite certificate inspected at source level; independent Euler kernel execution and CI checkpoint provenance assessment pending.
- Cross-project report-only pilot: [published receipt](https://github.com/thinkthoughts/DM3-lab/tree/83f3428a300e93221fbb7c5c37d588e973ee7da5/research/RLT-CERT-001/evidence/001e). 149 exact public axiom-set matches, 373 LG environment records, 19 tests, five expected execution exits; operator verified 20 file digests. Manifest SHA-256 8d02432c6d71df814a4076b7d054b03340612d6da3bb15dadce2f7b351d81982. Additional 224 environment records were not compared by a second parser. No new Lean execution or external acceptance claimed.

## Open collaborative questions

Agree on declaration scope, receipt schema and assurance levels; decide whether checkpoint certification requires full dependency replay or a separately documented trust boundary; define statement fidelity review and reviewer attribution; establish a shared repository and license by agreement. This draft does not prescribe a particular AI model, proof assistant implementation beyond the case studies, or organizational ownership.
