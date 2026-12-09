# t/1716 and t/1730: two type fixes and one alias removal

- ent-049 and ent-238 are typed `artifact` (dolce `non-agentive-functional-artifact`): both are non-binding strategy or recommendation documents; binding instruments (the executive orders) stay `legislation`. Comp-Linguist's rule and decision on t/1716.
- ent-479: alias `SOX` removed (0 hits in the 21,277 containers the mention matcher indexes, and a common word under a case-insensitive matcher). Comp-Linguist's decision on t/1730. The other aliases they listed (FCA, AISI, NRC, CISA, MIRI, EFF, NSF, FLI, CWC, SAMR) stay: hits measured and read, all the intended entity; the 57 AISI hits contain no US reference.
- Not in this change: ent-032's description rewrite. `Import-Entity` refuses to approve a person whose AI-drafted description no human has edited; the text needs a human edit first (filed on t/1716).
- Checked against origin/main on the committed blobs: exactly ent-049, ent-238 and ent-479 differ in entities.json (ent-049/ent-238: entity_type and dolce_category, ent-238 also last_modified; ent-479: aliases); exactly one vector (ent-479) changes; entity count 528 unchanged.
