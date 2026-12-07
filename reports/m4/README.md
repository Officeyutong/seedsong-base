# Seedsong M4 closeout draft

| Deliverable | Available evidence | Outstanding evidence |
| --- | --- | --- |
| Melt and remix | Gallery review, wallet signing, local receipt and confirmation controls in seedsong-ui | [Recorded hashes and provenance](acceptance.json); independent RPC recheck unavailable (HTTP 403) |
| Lineage | Public derivation in spec.md, independent reference, regression fixtures and UI verifier | Positive child OutPoint recorded; automated ordinary-mint negative control passes |
| Ensemble | [Event vector](../../vectors/ensemble-v2.json), WASM regression test and [16-second audio comparison](ensemble-demo.mp4) | Maintainer accepted playback; fixed vector passed twice in WASM |
| Documentation | [Chinese technical article](technical-article.zh.md), UI walkthrough and reproduction instructions | Public release and acceptance links |
| Community listening | [Listening session protocol](listening.md) | Recruitment, real responses, measured results and changes informed by feedback |

The demo uses the confirmed M3 record as conductor and three fixture DNAs. It
plays the first eight seconds of the conductor arrangement, then the same passage
with three participant parts. To reproduce the event check, build seedsong-js and
run `node --test wasm/seedsong-js/test/ensemble.test.mjs` from the repository root.

The original budget assigned USD 250 in development time to each milestone.
The committee approved USD 1,000 payable in CKB. The forum documents the M1
installments. Actual time, subsequent payments and any expenses still need to
be reconciled against the maintainer's records before this report is submitted.

M2 deployed the full decoder as a 159,758-byte ZIP containing 384,498 bytes
of WASM. The original 60 KB target was missed. The detailed scope adjustment
is recorded in [the M2 report](../m2/scope-adjustment.md).


## Recorded acceptance and automated checks

The maintainer accepted Melt, Remix, Lineage and Ensemble in this session.
[acceptance.json](acceptance.json) records the supplied transaction hashes and
child OutPoint, evidence provenance and limits. The public read-only RPC endpoints
returned HTTP 403 on recheck. The exact manually used negative OutPoint and the
signed browser receipts were not supplied. The automated negative-control
fixture is available in seedsong-ui/test/remix.test.ts.

- Native workspace — 18 tests passed. [Log](test-results/rust-workspace.log)
- Rebuilt JS/WASM workspace — 18 test files passed, including the two-pass ensemble vector. [Log](test-results/js-workspace.log)
- Seedsong UI — 64 tests passed, including derivation, lineage and listening feedback.
  [Log](test-results/ui-unit.log)

The first sandboxed JS build attempt failed because the sandbox could not
write the Cargo registry. The authorized retry rebuilt WASM and passed.
Browser interaction checks were not completed. The configured X11 display could not be opened; no headless run was substituted.

The 100-track listening collection and feedback UI live in seedsong-ui. Only
DNA, generation options, traits and reproducibility metadata are shipped.
The browser generates SVG and WAV locally with the collection's pinned decoder.
Real community ratings and a published feedback summary are still outstanding.
