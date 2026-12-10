# t/1781 batch 4 apply evidence

- Anchor: t/1781; authorization named in the record: t/1781#1 (TL work order t/1781#1; size and archive rulings t/1781#5, #7, #9).
- Tool: Publish-ClaimRunStore -Include InGit (#6555, #6565), run from origin/main against the run store C:\tmp\r5-full\claims-v2 (698 documents; this batch's 100).
- Documents: 100. Claims judged: 27906 (expected 27906), accepted: 26680 (expected 26680); counts_match = True. Recounted from the committed blobs (git show HEAD), not the working tree.
- Freeze record: data-mutations/t1781-b4/frozen_t1781_b4.json, sha256 74409cf81ed7092a85f9de92ec844164b4f09e67f1dceffa6e35be0dcfe8a528, 1204 targets, 0 removals.
- Committed blobs: 1204 targets checked, 0 sha256 mismatches against the record's file_sha256.
- Manifest paths: 1308 paths named by the manifests' enrich_current; 700 are in git, 608 are listed in the run's archived.json, 0 are missing.
- Left out of git: 911 archival files, archived (tar.gz, 44.1 MB) as claims-v2-r5/claims-v2-r5-batch4-archival.tar.gz, sha256 d6d2b9829f4e0894ead84a70ae20cd6d5df1777e6b1d5b74520f18bdabe41cfa, with a per-file list (each file's bytes and sha256) in the archive's claims-v2-r5-batch4-archival.files.json and in each run's archived.json.
- Bytes in git for this batch: 75642895 (72.1 MB) in 1204 files.
- Replaced pilot runs moved (not deleted) to the archive outside git: 0 ().
- Orphan scan of the whole run store (698 runs): files in enrich/ that no run manifest names: 2, both in future-jobs-report-2025-2026 (relations.89ece06c4dfb.jsonl and its calls log, a second execution of the relations pass at 2026-12-08 03:11 local; the manifest names relations.6f423ca5bd43, which the current code reproduces). They are not published: archived outside git in claims-v2-r5/orphans/claims-v2-r5-orphans.tar.gz (sha256 2a40c21c79f8dad28abbd273da0a7d87522111fbf46a423ad54385c9a2c3a9b7, 2 files, with a per-file list). No other run, in this or any other batch, has one.
