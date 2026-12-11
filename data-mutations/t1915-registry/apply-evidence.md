# t/1915: registry and dictionary aliases (TL t/1915#9 item 4)

Found in the t/1915 reads (CL, one reader, agent-labelled, never human-validated). Each change with its reason:

1. ent-560 "DARPA In the Moment program": alias "In the Moment" is KEPT after the TL recount (p/140#648): removing it would make the next rebuild drop the 2 real DARPA mentions. Case-sensitive matching for that alias is the real fix (Shared Lib, asked by the TL). Original reasoning, for the record: the alias The alias matches the everyday phrase ("step in the moment a risk occurs", "appearing correct in the moment") and linked unrelated nodes: 3 of the 33 entity adds of the global-reconcile scratch run, 2 of them wrong in the third blind sample (saf-desires-036, saf-beliefs-143). The full name still matches. No node on main stores an ent-560 link today (checked), so no node changes.
2. governance_adaptive: six generic phrases removed: "ai governance", "governance of ai", "govern ai", "general ai governance", "ai governance debate", "ai specific governance". The term means governance that evolves dynamically with technology; these phrases describe AI governance in general, so every governance node linked it (17 nodes on "ai governance" alone). "predistributive ai governance" and the other phrases stay.

Considered and NOT changed:
- legal_personhood_liability: the wrong links (4 of 4 in the third sample) were embedding proposals, not phrase hits (its used_by_nodes is empty), so narrowing its phrases would not have changed them; the cause is the sense vector, which propose-only now keeps out of the nodes. Its phrase "incorporation" is an everyday word and could go later with its own evidence.
- control_optimization "resource allocation": 4 of 9 linked nodes read right (nodes about AI optimizing societal resource allocation), 5 wrong; mixed, not plainly misassigned.

Writer: the canonical writer of reconcile_grounding.py; it reproduced both files byte for byte before the edit. ent-560 now has "aliases": [] like 654 other entities.

## Added after the TL recount (t/1915, p/140#646)

entity_mentions.json: 3 alias-discovered ent-560 mentions existed on main. Read against their source text:
- sei:acc-beliefs-044 (offset 565, 'In the Moment') and summary:ai-military-decision-making-harnessing-advantages-avoiding-2026#fc-9 (offset 9, 'In the Moment'): both are the claim "DARPA's 'In the Moment' program aims to help human decision-makers in medical triage emergencies". That IS the DARPA program: KEPT. (The next Update-EntityMentionIndex rebuild will drop them, because the full name "DARPA In the Moment program" does not match "DARPA's 'In the Moment' program"; if the TL wants them to survive a rebuild, an alias such as "'In the Moment' program" is the way, a separate decision.)
- summary:military-ai-policy-by-contract-limits-procurement-as-2026#saf-kp-1 (offset 137, 'in the moment'): "the government is the first and often only interpreter in the moment": not the program. REMOVED; the container held only that mention, so the container is removed (absence of a container means no links).

Links that came from the 6 removed governance_adaptive phrases (35 node links stored on main; they stay on the nodes, this PR does not touch them; they show as removals in the propose-only queue): 'ai governance' 31 (acc-intentions-074, -080, -088; saf-intentions-051, -058, -077, -160, -080, -084, -085, -086, -139, -156, -201; saf-beliefs-141, -211, -239; skp-intentions-013, -035, -094, -102, -108, -111, -137, -163; skp-beliefs-132, -142, -148, -171, -212; skp-desires-069), 'governance of ai' 2 (acc-desires-028, skp-intentions-145), 'govern ai' 2 (acc-intentions-127, saf-desires-007); 'general ai governance', 'ai governance debate', 'ai specific governance' and 'predistributive ai governance' have no stored link.

## Final scope (TL recount p/140#648)
The alias removal is dropped: entities.json is NOT changed. This PR changes two files: governance_adaptive (6 phrases removed) and entity_mentions.json (the 1 lowercase 'in the moment' mention removed; the 2 DARPA mentions kept). The 35 stored governance links go to the review queue.
