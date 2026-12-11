# t/1913 node grounding: apply evidence

Run: research/comp-linguist/scripts/reconcile_grounding.py --nodes <25 ids> --apply, AI_TRIAD_DATA_ROOT=scratch worktree on data main c696e4e2. 25 nodes re-resolved: the 16 D-106 nodes (#169) and the 11 nodes with a corrected plain_description (#170); 2 ids are in both = 25 distinct. Agent output, never human-validated. Hash-gated: only nodes whose stored grounding differs are written.

## Node changes (10 of 25; the other 15 resolve to the stored grounding)

- saf-desires-009 concept_refs: [{"ref": "term:autonomy_human", "surface": "human autonomy", "method": "surface", "link_confidence": 1, "status": "linked"}, {"ref": "term:control_hum -> [{"ref": "term:autonomy_human", "surface": "human autonomy", "method": "surface", "link_confidence": 1.0, "status": "linked"}, {"ref": "term:control_human_agency", "surface": "human autonomy", "method": "surface", "link_confidence": 1.0, "status": "linked"}, {"ref": "term:moral_agency_ai", "surface": "", "method": "embedding", "link_confidence": 0.5627, "status": "proposed"}, {"ref": "term:safety_existential", "surfa
- saf-beliefs-060 entity_refs: [{"ref": "ent-113", "surface": "Direct Preference Optimization", "method": "exact", "link_confidence": 1, "match_level": "exact", "status": "linked"}, -> [{"ref": "ent-113", "surface": "DPO", "method": "alias", "link_confidence": 1.0, "match_level": "exact", "status": "linked"}, {"ref": "ent-139", "surface": "RLHF", "method": "exact", "link_confidence": 1.0, "match_level": "exact", "status": "linked"}]
- saf-desires-032 concept_refs: null -> [{"ref": "term:accountability_institutional", "surface": "", "method": "embedding", "link_confidence": 0.5548, "status": "proposed"}]
- saf-intentions-268 concept_refs: null -> [{"ref": "term:alignment_compliance", "surface": "", "method": "embedding", "link_confidence": 0.5516, "status": "proposed"}]
- saf-beliefs-306 concept_refs: null -> [{"ref": "term:accountability_institutional", "surface": "legal liability", "method": "surface", "link_confidence": 1.0, "status": "linked"}]
- saf-beliefs-307 concept_refs: null -> [{"ref": "term:capabilities_scaling", "surface": "", "method": "embedding", "link_confidence": 0.5988, "status": "proposed"}]
- saf-beliefs-308 concept_refs: null -> [{"ref": "term:commercial_alignment", "surface": "", "method": "embedding", "link_confidence": 0.6192, "status": "proposed"}]
- saf-beliefs-309 concept_refs: null -> [{"ref": "term:deployment_gated", "surface": "", "method": "embedding", "link_confidence": 0.5659, "status": "proposed"}, {"ref": "term:energy_infrastructure", "surface": "", "method": "embedding", "link_confidence": 0.5923, "status": "proposed"}, {"ref": "term:governance_adaptive", "surface": "", "method": "embedding", "link_confidence": 0.5659, "status": "proposed"}, {"ref": "term:regulation_precautionary", "surfac
- skp-intentions-177 concept_refs: null -> [{"ref": "term:accountability_market", "surface": "", "method": "embedding", "link_confidence": 0.5839, "status": "proposed"}]
- skp-beliefs-340 concept_refs: null -> [{"ref": "term:documented_present_harm", "surface": "algorithmic bias", "method": "surface", "link_confidence": 1.0, "status": "linked"}]

## entity_mentions.json
Only node:saf-beliefs-060 (Direct Preference Optimization -> DPO alias at offset 148, ent-113; text hash updated for the corrected plain_description) and node:saf-desires-009 (text hash and extracted_at) change; container order kept as on main; all sei:* and summary containers untouched.

## dictionary/standardized (18 files)
Only the used_by_nodes list changes (derived from the forward concept_refs).

