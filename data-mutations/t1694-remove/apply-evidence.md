# t/1694 fast fix: remove 6 wrong Wikipedia links added by #142

ent-250 Nature, ent-294 Transformer, ent-144 Pegasus, ent-324 Gospel, ent-415 Polis, ent-437 Prometheus: each linked a bare one-word Wikipedia title that is a different topic (the natural world, the electrical device, the mythological horse, the Christian gospels, the Greek city-state, the Titan). Found by Comp-Linguist (t/1694#14), confirmed by the TL on main (p/151#25). Each entity now has `external_refs: []`. Correct pages (Nature_(journal), Transformer_(deep_learning), Pegasus_(spyware), Pol.is, Prometheus_(software), The_Gospel_(AI)) are not added here; they go through the re-check.
Only `external_refs` and `last_modified` of the six ids change (checked against origin/main on the committed blob).
