import json,sys,hashlib,subprocess,shutil
from pathlib import Path
sys.path.insert(0,'C:/Users/jsnov/repos/ai-triad-data/.github/scripts')
import freeze_record_check as F
which=sys.argv[1]  # 'sources' or 'data'
wt=Path(sys.argv[2])
d=json.load(open('C:/tmp/t1109r/rec/draft.json'))[which]
draftsha='fb9710769f50638d0087e371a4622270c7b55bb7603e11eab798f186e3723edf'
out=wt/'data-mutations'/'t1109'; out.mkdir(parents=True,exist_ok=True)
files={}
for t in d['targets']:
    p=t['file']; files[p]=dict(pre_sha256=d['pre'][p],output_sha256=d['out'][p])
rec=dict(ticket='t/1109',go='t/1109#21',go_note='TL hash-bound go t/1109#21, corrected by t/1109#22: bound to draft C:/tmp/t1109r/rec/draft.json sha256 '+draftsha+', the record hashes below and the output sha256s in `files`.',
  sha256=d['hash'],targets=d['targets'],
  operation=f'replace the {len(files)} listed files with the t/1109 pilot outputs (Invoke-BatchSummary -ForceAll on the merged multi-span prompt, gemini-3.5-flash-lite, scratch run C:/tmp/t1109r, research main eb183cf53); LF',
  excluded='turbulent-ai-era-2026 (pilot output not used; its clean rerun may follow as its own record)',
  hash_basis='sha256 of the LF bytes (CRLF turned into LF); record_hash covers the target PATHS only, so the output sha256s in files are part of the go',
  data_base_commit='8374af8872908f7b2575bf3ab3246fc758435c39',sources_base_commit='c3b0684d60fe40fd1ecb42de5c14e71d6fe4b86c',files=files)
fn=out/f'frozen_t1109_{"summaries" if which=="data" else "metadata"}.json'
json.dump(rec,open(fn,'w',encoding='utf-8',newline='\n'),indent=1,ensure_ascii=False,sort_keys=True); open(fn,'a',newline='\n').write('\n')
assert F.record_hash(rec['targets'])==rec['sha256']
print(fn,rec['sha256'])
