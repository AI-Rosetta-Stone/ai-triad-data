# t/2573: Community short titles, apply evidence

- Ticket t/2573 (op-eds) and t/2538 (chats). Go: t/2573#68. Applied 2026-12-24, 12:00 to 12:02 EST, to the production `community` container.
- Record: `record_community_titles.json` (hashes only), committed and pushed before the write.
- Code: `opedTitleBackfillCli.ts` / `chatTitleBackfillCli.ts` `apply`, research repo at `8bdcc50d8`.
- Op-eds: canary written 1; repeat written 0, already titled 1; full written 4, already titled 1; repeat written 0, already titled 5. Excluded 4.
- Chat: written 1; repeat written 0, already titled 1. Excluded 1.
- Every successful run: 0 conflicts, 0 missing. Two earlier canary attempts wrote nothing (the grant's path condition was wrong; fixed).
- List indexes: copied, marked stale, rebuilt by the server. Op-eds 12 entries before and after (5 titled); chats 13 before and after (1 titled).
- Independent check: ServerStorage, 12:02 EST, passed (t/2573#80).
- Rollback: the CLI's `rollback` with the private backup directories, then refresh both indexes.
