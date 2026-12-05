#!/usr/bin/env python3
"""t/1208: adds the 14 new summaries/<id>.json of frozen_t1208_summaries.json. Refuses if a target already exists, or a scratch output (LF) differs from output_sha256, or its doc_id differs from its file name; writes nothing then.
Usage: apply_t1208_summaries.py --repo <worktree> --record <record.json> --outputs <dir laid out as the targets> [--mode apply]"""
import json,hashlib,sys,argparse
from pathlib import Path
ap=argparse.ArgumentParser();ap.add_argument('--repo',required=True);ap.add_argument('--record',required=True);ap.add_argument('--outputs',required=True);ap.add_argument('--mode',default='dry-run',choices=['dry-run','apply']);a=ap.parse_args()
rec=json.load(open(a.record,encoding='utf-8'));lf=lambda b:b.replace(b'\r\n',b'\n');sha=lambda b:hashlib.sha256(b).hexdigest()
bad=[];new={}
for p,f in rec['files'].items():
    if (Path(a.repo)/p).exists(): bad.append(('already exists',p));continue
    o=Path(a.outputs)/p
    if not o.is_file(): bad.append(('output missing',p));continue
    ob=lf(o.read_bytes())
    if sha(ob)!=f['output_sha256']: bad.append(('output_sha256 differs',p));continue
    if json.loads(ob.decode('utf-8')).get('doc_id')!=Path(p).stem: bad.append(('doc_id differs from the file name',p));continue
    new[p]=ob
print(f'files {len(rec["files"])} problems {len(bad)}')
for b in bad: print(' ',*b)
if bad: sys.exit(1)
if a.mode=='apply':
    for p,b in new.items(): (Path(a.repo)/p).write_bytes(b)
    print('wrote',len(new))
