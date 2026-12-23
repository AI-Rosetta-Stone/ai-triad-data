# t/2934: restore the 25 degraded summaries and strip unresolved node links (T2 data-mutation)

Anchor: t/2934. Ruling: t/2934#13 (Tech Lead). PI decision: **D-247**. **Not to merge before D-247 is answered.**

## Cause
ai-triad-data `f8d25607` (2026-12-17) changed 48 summaries after #196/#197, among them all 25 that #196 excluded as degraded, and the 7 whose invented node links #196 had stripped.

## Targets (37 files, frozen in `frozen_restore.json`)
- **25 degraded summaries** restored byte for byte to `f8d25607^` (63d7f37ad3). The list equals Comp-Linguist's `research/comp-linguist/analyses/t2394/degraded-25.txt` (0 differences).
- **7 previously stripped** restored byte for byte to `f8d25607^`. Checked first: they differ from HEAD only in `linked_taxonomy_nodes`.
- **5 re-imports** with the same defect, edited textually: only the unresolved ids change (array element removed; `taxonomy_node_id` / `resolved_node_id` set to null). The parsed result equals the old document with only those values changed.
- Kept as they are: the held `fools-gold-...` summary and the other 15 re-imports' content.

## Checks
- Before: 12 summaries held 15 node ids that are in no taxonomy file. After: 0.
- No taxonomy, debate or index file changes. No model calls; cost 0.
- `source_evidence_index.json` is NOT rebuilt here; it follows in its own PR (t/2934#10).

## The 25
- `ai-contracting-practical-legal-guidance-growing-businesses-2026.json`
- `anthropic-pays-authors-15-billion-settle-copyright-2026-1.json`
- `applying-ostroms-principles-age-artificial-intelligence-2026.json`
- `artificial-intelligence-investment-management-regulatory-2026.json`
- `context-decay-orchestration-drift-rise-silent-failures-ai-2026.json`
- `documentation-paradox-ai-corporate-duty-record-2026.json`
- `dreyfus-revisited-third-wave-artificial-intelligence-2026.json`
- `energy-efficiency-requirements-under-eu-ai-act-2026.json`
- `federal-court-rules-clients-ai-generated-documents-not-2026.json`
- `generative-ai-end-user-license-agreements-what-users-need-2026.json`
- `googles-water-stewardship-commitments-local-communities-2026.json`
- `holding-ai-accountable-addressing-ai-related-harms-through-2026.json`
- `how-tell-ai-what-do-part-ii-2026.json`
- `logic-collective-action-analytical-report-theory-groups-2026.json`
- `name-right-regime-microsoft-shareholder-suit-limits-ai-2026-1.json`
- `next-music-asset-how-no-fakes-act-could-reshape-music-2026.json`
- `oecd-framework-classification-ai-systems-2026.json`
- `practical-tech-leader-2026-1.json`
- `regulatory-sandbox-ai-2026.json`
- `responsible-ai-overview-from-explainability-responsibility-2026-1.json`
- `skin-game-dear-business-why-ai-value-demands-shared-2026.json`
- `state-statutes-project-2026.json`
- `thaler-v-vidal-2026-1.json`
- `theory-economic-regulation-2026-1.json`
- `towards-coordinated-global-approach-ai-environmental-2026.json`

## Rollback
Restore the 37 files to their `before_sha256` blobs (the parent commit of this change).
