# Seedsong M4 closeout draft

| Deliverable | Available evidence | Outstanding evidence |
| --- | --- | --- |
| Melt and remix | Gallery review, wallet signing, local receipt and confirmation controls in seedsong-ui | Confirmed testnet burn and remix hashes |
| Lineage | Public derivation in spec.md, independent reference, regression fixtures and UI verifier | Verified child OutPoint and ordinary-mint negative control in the deployed UI |
| Ensemble | [Event vector](../../vectors/ensemble-v2.json), WASM regression test and [16-second audio comparison](ensemble-demo.mp4) | Manual wallet playback on the deployment |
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
