# t/1694 fast fix 2: remove 3 more wrong Wikipedia links

ent-160 Mark Walters, ent-386 Eric Martinez, ent-167 Red Wolf. Found by comparing the lead sentence of every linked page (all 157 from #142) with the entity description: the pages are a footballer, a politician and an animal, the entities are a radio host, an AI-and-law researcher and a facial recognition system. Only `external_refs` and `last_modified` of the three ids change (checked against origin/main).
