#!/usr/bin/env python3
"""Applies frozen_t1109_<summaries|metadata>.json in this repo: for each target, checks the HEAD blob hashes (LF) to pre_sha256 and the
scratch output hashes (LF) to output_sha256, then writes the output (LF) over the file. Refuses on any mismatch; writes nothing then.
Usage: apply_t1109.py --repo <worktree> --record <record.json> --outputs <dir with the output files, laid out as the targets> --mode dry-run|apply"""
import json,hashlib,subprocess,sys,argparse
from pathlib import Path
ap=argparse.ArgumentParser();ap.add_argument('--repo',required=True);ap.add_argument('--record',required=True);ap.add_argument('--outputs',required=True);ap.add_argument('--mode',choices=['dry-run','apply'],required=True);a=ap.parse_args()
rec=json.load(open(a.record,encoding='utf-8'));lf=lambda b:b.replace(b'\r\n',b'\n');sha=lambda b:hashlib.sha256(b).hexdigest()
bad=[];new={}
for p,f in rec['files'].items():
    try: pre=lf(subprocess.run(['git','-C',a.repo,'show',f'HEAD:{p}'],capture_output=True,check=True).stdout)
    except subprocess.CalledProcessError: bad.append(('not in HEAD',p));continue
    if sha(pre)!=f['pre_sha256']: bad.append(('pre_sha256 differs',p))
    o=Path(a.outputs)/p
    if not o.exists(): bad.append(('output missing',p));continue
    ob=lf(o.read_bytes())
    if sha(ob)!=f['output_sha256']: bad.append(('output_sha256 differs',p))
    new[p]=ob
print(f'files {len(rec["files"])} problems {len(bad)}')
for b in bad: print(' ',*b)
if bad: sys.exit(1)
if a.mode=='apply':
    for p,b in new.items(): (Path(a.repo)/p).write_bytes(b)
    print('wrote',len(new))
