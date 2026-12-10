# t/1781 batch 5 apply evidence

- Anchor: t/1781; authorization named in the record: t/1781#1 (TL work order t/1781#1; size and archive rulings t/1781#5, #7, #9).
- Tool: Publish-ClaimRunStore -Include InGit (#6555, #6565), run from origin/main against the run store C:\tmp\r5-full\claims-v2 (698 documents; this batch's 100).
- Documents: 100. Claims judged: 22495 (expected 22495), accepted: 21217 (expected 21217); counts_match = True. Recounted from the committed blobs (git show HEAD), not the working tree.
- Freeze record: data-mutations/t1781-b5/frozen_t1781_b5.json, sha256 bee3d0075e863fc8e2997e94492ac095969a2b7406161e217ff437fce0fbde54, 1200 targets, 0 removals.
- Committed blobs: 1200 targets checked, 0 sha256 mismatches against the record's file_sha256.
- Manifest paths: 1294 paths named by the manifests' enrich_current; 700 are in git, 594 are listed in the run's archived.json, 0 are missing.
- Left out of git: 894 archival files, archived (tar.gz, 35.3 MB) as claims-v2-r5/claims-v2-r5-batch5-archival.tar.gz, sha256 8fb051ad582fde739eccd467076b5db3695e2b3d9a0303422032513218249aaf, with a per-file list (each file's bytes and sha256) in the archive's claims-v2-r5-batch5-archival.files.json and in each run's archived.json.
- Bytes in git for this batch: 57387495 (54.7 MB) in 1200 files.
- Replaced pilot runs moved (not deleted) to the archive outside git: 0 ().
