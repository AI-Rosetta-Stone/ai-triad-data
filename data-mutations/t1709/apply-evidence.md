# t/1709: regenerate taxonomy/Origin/source_evidence_index.json (element 8a, T2 data-mutation)

Anchor: t/1709 (TL route t/1709#3; the frozen record's `go` cites it). The hash-bound go and the Second Opinion clearance and Quality recount are separate comments on the ticket and are required BEFORE merge. No model spend (the builder is deterministic).

## Inputs (all read-only)
- data: ai-triad-data origin/main `0a4bb6e0` (after #136-#141 and #135, CI re-encode included)
- sources: ai-triad-sources origin/main `bea6045` (`bea6045fa6a2558fa41b3c1e466c42575595f477`)
- research: origin/main `38ba74bff2419204ac3643500e386489cde59567`; builder `scripts/build-evidence-index.py`, git blob sha `e6265765cb2541cddf0efeceb222fb1b7a7fbda8`; legacy-chunk manifest `docs/specs/source-identity-legacy-chunks.json` from the same commit

## Command and reproduction
`python -I scripts/build-evidence-index.py --out <outside both roots> --data-root <data> --sources-root <sources>`; run twice: byte-identical.
- output sha256 `fefe9e25775d23cf041df501d9c22ede1db096aef52ba950ae54bfba68b33b4f` (9,920,431 bytes; committed index before: 9,481,589 bytes)
- builder summary: 1,091 nodes from 951 summaries; 182 marked copies folded; 2,586 via-tagged entries; 16 listed chunks folded; 154 chunk_of-tagged entries; 0 invalid marks. WARNs: 1 summary not in the manifest (its own document), 51 summaries with no source dir (each its own document, unchanged from before).

## Diff against the committed index
- nodes 1,050 to 1,091 (+41, 0 removed); 197 nodes changed; facts 5,678 to 6,065 (+387); keyPoints 10,920 to 11,325 (+405).
- the landed summaries now contribute links: societal-impact-open-foundation-models 26, investigating-alignment-faking-goal-guarding 76, peer-preservation-frontier-models 27, evaluating-ai-safety-alignment-across-scaffold 71, washington-cant-afford-ignore-ais-warning-shot 11 (0 in the old index).
- format identical (2-space JSON, LF, one trailing newline, no CR).

## Frozen record
`data-mutations/t1709/frozen_source_evidence_index.json`: one target (`taxonomy/Origin/source_evidence_index.json`), record hash `f07d0ee3e4612509a28c31f828dda204a1bf5516c94dde9586f1018d12f0e569` (`freeze_record_check.py hash`).

## Dependants that go stale and are NOT regenerated here (one follow-up ticket each)
entity_mentions (sei: buckets; #135 rewrote entity_mentions.json), the entity-extraction proposals, the BDI evidence-boost weights (t/1093).
