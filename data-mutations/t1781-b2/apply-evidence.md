# t/1781 batch 2 apply evidence

- Anchor: t/1781; authorization named in the record: t/1781#1 (TL work order t/1781#1; size and archive rulings t/1781#5, #7, #9).
- Tool: Publish-ClaimRunStore -Include InGit (#6555, #6565), run from origin/main against the run store C:\tmp\r5-full\claims-v2 (698 documents; this batch's 100).
- Documents: 100. Claims judged: 24490 (expected 24490), accepted: 22884 (expected 22884); counts_match = True. Recounted from the committed blobs (git show HEAD), not the working tree.
- Freeze record: data-mutations/t1781-b2/frozen_t1781_b2.json, sha256 c90abd5a8df64334f275c4d52ddba023b3c4741ececca9b58d9400399cd91ff0, 1200 targets, 0 removals.
- Committed blobs: 1200 targets checked, 0 sha256 mismatches against the record's file_sha256.
- Manifest paths: 1316 paths named by the manifests' enrich_current; 700 are in git, 616 are listed in the run's archived.json, 0 are missing.
- Left out of git: 916 archival files, archived (tar.gz, 38.6 MB) as claims-v2-r5/claims-v2-r5-batch2-archival.tar.gz, sha256 2c9ae064704e8e571584a39b50febb1cb6be4ab17f51da67ccb54cfd17d727ec, with a per-file list (each file's bytes and sha256) in the archive's claims-v2-r5-batch2-archival.files.json and in each run's archived.json.
- Bytes in git for this batch: 64171267 (61.2 MB) in 1200 files.
- Replaced pilot runs moved (not deleted) to the archive outside git: 0 ().
