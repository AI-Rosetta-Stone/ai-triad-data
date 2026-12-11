# t/1915 (B): dictionary aliases plainly misassigned

Found in the t/1915 reads of linked concept_refs (agent reader, never human-validated; CL). Two changes, each with its reason:

1. "frontier models": removed from capabilities_scaling.characteristic_phrases, added to capability_frontier.characteristic_phrases. capabilities_scaling is the sense "scaling is inherently beneficial"; the phrase links any node that merely mentions frontier models (9 nodes; in the t/1915b sample 3 of 15 linked adds were wrong for this reason, e.g. a safetyist node on peer-preservation in frontier models). capability_frontier is "the most advanced AI capabilities at the cutting edge" and already carries the singular "frontier model"; the plural does not match the singular under the word-boundary match, so it is added. TL ruling t/1915#5.
2. "blind spot": removed from technological_progress_contested.characteristic_phrases. It is an everyday phrase that has nothing to do with progress being contested; it linked 5 nodes to that term.

Not changed, listed for the TL to decide: "ai governance" -> governance_adaptive (17 links; a generic phrase on a term meaning governance that evolves dynamically) and "resource allocation" -> control_optimization (8 links). Surfaces claimed by more than one term (17 of them, incl. "technological progress", "human oversight") are handled in the matcher by NOT linking them (t/1915 A), not here.

Writer: the canonical writer of reconcile_grounding.py; it reproduced the 3 files byte for byte before the edit. used_by_nodes is untouched; the next grounding reconcile re-derives it.
