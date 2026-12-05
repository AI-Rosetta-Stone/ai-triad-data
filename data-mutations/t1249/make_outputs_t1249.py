#!/usr/bin/env python3
"""t/1249: build the repaired summaries from the frozen span map (never re-derived at apply time).

Reads changes.json (the 239 verified key-point verbatim spans: doc, pov, kp, span, old, new) and, for each doc, replaces
exactly those JSON string tokens in the committed summary text (a token swap, so every other byte stays), then proves the
result structurally: the parsed output equals the parsed input except at the listed paths, where it equals `new`.
Usage: make_outputs.py --repo <data worktree> --changes changes.json --out <dir> [--files-record out.json]
"""
import argparse, hashlib, json, re, sys
from pathlib import Path

TOKEN = re.compile(r'"(?:[^"\\]|\\.)*"')
sha = lambda b: hashlib.sha256(b).hexdigest()


def string_tokens(text):
    """Yield (start, end, path, value) for every JSON string VALUE (not key) in text, path as a tuple of keys/indexes."""
    i = 0; n = len(text); out = []
    def ws():
        nonlocal i
        while i < n and text[i] in ' \t\r\n': i += 1
    def val(path):
        nonlocal i
        ws(); c = text[i]
        if c == '{':
            i += 1; ws()
            if text[i] == '}': i += 1; return
            while True:
                ws(); m = TOKEN.match(text, i); key = json.loads(m.group(0)); i = m.end(); ws(); assert text[i] == ':'; i += 1
                val(path + (key,)); ws()
                if text[i] == ',': i += 1; continue
                assert text[i] == '}'; i += 1; return
        if c == '[':
            i += 1; ws()
            if text[i] == ']': i += 1; return
            k = 0
            while True:
                val(path + (k,)); k += 1; ws()
                if text[i] == ',': i += 1; continue
                assert text[i] == ']'; i += 1; return
        if c == '"':
            m = TOKEN.match(text, i); out.append((m.start(), m.end(), path, json.loads(m.group(0)))); i = m.end(); return
        m = re.compile(r'[^,\]\}\s]+').match(text, i); i = m.end()
    val(())
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', required=True); ap.add_argument('--changes', required=True); ap.add_argument('--out', required=True)
    a = ap.parse_args()
    rows = json.load(open(a.changes, encoding='utf-8'))
    by = {}
    for r in rows:
        by.setdefault(r['doc'], []).append(r)
    files = {}
    problems = []
    for doc, rs in sorted(by.items()):
        rel = f'summaries/{doc}.json'
        raw = (Path(a.repo) / rel).read_bytes()
        text = raw.decode('utf-8')
        if '\r' in text:
            problems.append((rel, 'CR in file')); continue
        want = {}
        for r in rs:
            want.setdefault(r['old'], []).append(r)
        # path-aware: each listed span is replaced at its own path only (excerpt_context and other fields stay)
        paths = {}
        for r in rs:
            kp = ('pov_summaries', r['pov'], 'key_points', r['kp'], 'verbatim')
            paths[kp if r['span'] < 0 else kp + (r['span'],)] = r
        out = []; pos = 0; hit = set()
        for s_, e_, path, val in string_tokens(text):
            r = paths.get(path)
            if r is not None:
                if val != r['old']:
                    problems.append((rel, f'path {path} holds a different text than the frozen old text')); continue
                out.append(text[pos:s_]); out.append(json.dumps(r['new'], ensure_ascii=False)); pos = e_; hit.add(path)
        out.append(text[pos:])
        newtext = ''.join(out)
        for pth in paths:
            if pth not in hit: problems.append((rel, f'path {pth} not found'))
        # structural proof: only the listed paths differ, and they equal `new`
        a_doc = json.loads(text); b_doc = json.loads(newtext)
        for r in rs:
            kp = b_doc['pov_summaries'][r['pov']]['key_points'][r['kp']]
            got = kp['verbatim'] if r['span'] < 0 else kp['verbatim'][r['span']]
            if got != r['new']:
                problems.append((rel, f"path {r['pov']}[{r['kp']}].{r['span']} is not the new text"))
            kp0 = a_doc['pov_summaries'][r['pov']]['key_points'][r['kp']]
            if (kp0['verbatim'] if r['span'] < 0 else kp0['verbatim'][r['span']]) != r['old']:
                problems.append((rel, f"path {r['pov']}[{r['kp']}].{r['span']} is not the old text"))
            if r['span'] < 0: kp['verbatim'] = kp0['verbatim']
            else: kp['verbatim'][r['span']] = kp0['verbatim'][r['span']]
        if a_doc != b_doc:
            problems.append((rel, 'collateral change outside the listed spans'))
        outp = Path(a.out) / rel
        outp.parent.mkdir(parents=True, exist_ok=True)
        outp.write_bytes(newtext.encode('utf-8'))
        files[rel] = {'pre_sha256': sha(raw), 'pre_bytes': len(raw), 'output_sha256': sha(newtext.encode('utf-8')), 'output_bytes': len(newtext.encode('utf-8')), 'spans': len(rs)}
    print(f'files {len(files)} spans {sum(f["spans"] for f in files.values())} problems {len(problems)}')
    for p in problems: print(' ', *p)
    if problems: sys.exit(1)
    json.dump(files, open(Path(a.out) / 'files.json', 'w', encoding='utf-8', newline='\n'), indent=1, sort_keys=True)


main()
