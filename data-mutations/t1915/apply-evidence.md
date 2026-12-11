# t/1915: remove the 7 wrong refs #172 added

Source: #172 (data main 7b07dfc8) added 12 concept_refs on 8 nodes by embedding or surface match. The t/1915#4 read (CL, one reader, agent-labelled, never human-validated) judged each against the node text: 7 wrong, 2 borderline, 3 right. This PR removes the 7 wrong ones only. The 2 borderline (saf-intentions-268 -> alignment_compliance, saf-beliefs-308 -> commercial_alignment) and the 3 right ones are kept.

| node | ref removed | method / status | why wrong |
|---|---|---|---|
| saf-desires-009 | term:moral_agency_ai | embedding 0.5627, proposed | the node is a clinician's own ethical judgment; that is human moral agency, not whether an AI can be a moral agent |
| saf-beliefs-306 | term:accountability_institutional | surface 'legal liability', linked | the surface occurs only in the node's Excludes clause ('legal liability for those outputs'); the node is about tracing inputs to outputs |
| skp-intentions-177 | term:accountability_market | embedding 0.5839, proposed | the node mandates compulsory levies on AI firms for public media; that is regulation, not market accountability |
| saf-beliefs-309 | term:deployment_gated | embedding 0.5659, proposed | the node is about the multi-year time to build weight-security measures; not deployment gating |
| saf-beliefs-309 | term:energy_infrastructure | embedding 0.5923, proposed | it excludes data-centre protocols; not about power |
| saf-beliefs-309 | term:governance_adaptive | embedding 0.5659, proposed | no adaptive-governance content |
| saf-beliefs-309 | term:regulation_precautionary | embedding 0.5585, proposed | no regulation content |

Effect: saf-beliefs-306, saf-beliefs-309 and skp-intentions-177 lose their concept_refs key (they had only these refs); saf-desires-009 keeps autonomy_human, control_human_agency, safety_existential. The 7 term files lose that node id from used_by_nodes (moral_agency_ai becomes []). entity_mentions.json, grounding_index.json (hash over node text) and every other node are untouched.

Writer: the canonical writer of reconcile_grounding.py (integral floats as ints, LF); before any edit it reproduced all 9 files byte for byte.
