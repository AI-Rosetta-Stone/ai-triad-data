# t/1781 batch 1 apply evidence

- Anchor: t/1781; authorization named in the record: t/1781#1 (TL work order t/1781#1; size and archive rulings t/1781#5, #7, #9).
- Tool: Publish-ClaimRunStore -Include InGit (#6555, #6565), run from origin/main against the run store C:\tmp\r5-full\claims-v2 (698 documents; this batch's 100).
- Documents: 100. Claims judged: 23874 (expected 23874), accepted: 22430 (expected 22430); counts_match = True. Recounted from the committed blobs (git show HEAD), not the working tree.
- Freeze record: data-mutations/t1781-b1/frozen_t1781_b1.json, sha256 7876526aa90a06d164e82298ded5e3f8f400ecb239fa2e453918ea30d0ef609e, 1200 targets, 6 removals.
- Committed blobs: 1200 targets checked, 0 sha256 mismatches against the record's file_sha256.
- Manifest paths: 1294 paths named by the manifests' enrich_current; 700 are in git, 594 are listed in the run's archived.json, 0 are missing.
- Left out of git: 894 archival files, archived (tar.gz, 37.7 MB) as claims-v2-r5/claims-v2-r5-batch1-archival.tar.gz, sha256 62ed19b09a9333b50ae604a80a6f54539830a63b66f58cac297f04f51f5b7a55, with a per-file list (each file's bytes and sha256) in the archive's claims-v2-r5-batch1-archival.files.json and in each run's archived.json.
- Bytes in git for this batch: 60264919 (57.5 MB) in 1200 files.
- Replaced pilot runs moved (not deleted) to the archive outside git: 1 (ai-regulation-competition-arbitrage-regulatory-capture-2026/20261207T050000Z-v5c413).
