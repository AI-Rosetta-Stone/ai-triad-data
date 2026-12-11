# t/1915: registry and dictionary aliases (TL t/1915#9 item 4)

Found in the t/1915 reads (CL, one reader, agent-labelled, never human-validated). Each change with its reason:

1. ent-560 "DARPA In the Moment program": alias "In the Moment" removed. The alias matches the everyday phrase ("step in the moment a risk occurs", "appearing correct in the moment") and linked unrelated nodes: 3 of the 33 entity adds of the global-reconcile scratch run, 2 of them wrong in the third blind sample (saf-desires-036, saf-beliefs-143). The full name still matches. No node on main stores an ent-560 link today (checked), so no node changes.
2. governance_adaptive: six generic phrases removed: "ai governance", "governance of ai", "govern ai", "general ai governance", "ai governance debate", "ai specific governance". The term means governance that evolves dynamically with technology; these phrases describe AI governance in general, so every governance node linked it (17 nodes on "ai governance" alone). "predistributive ai governance" and the other phrases stay.

Considered and NOT changed:
- legal_personhood_liability: the wrong links (4 of 4 in the third sample) were embedding proposals, not phrase hits (its used_by_nodes is empty), so narrowing its phrases would not have changed them; the cause is the sense vector, which propose-only now keeps out of the nodes. Its phrase "incorporation" is an everyday word and could go later with its own evidence.
- control_optimization "resource allocation": 4 of 9 linked nodes read right (nodes about AI optimizing societal resource allocation), 5 wrong; mixed, not plainly misassigned.

Writer: the canonical writer of reconcile_grounding.py; it reproduced both files byte for byte before the edit. ent-560 now has "aliases": [] like 654 other entities.
