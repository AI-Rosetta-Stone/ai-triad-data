#!/usr/bin/env node
// t/1348: wrap a single-object confidence_history / priority_history / operationality_history in a one-entry array.
// Reads the FROZEN record (frozen_t1348.json: the exact (file, node, field) pairs and each value's sha256); never recomputes the target set.
// Output format = the canonical one (JSON.stringify(o, null, 2) + "\n", what scripts/json-canonical.mjs writes; every input file round-trips byte-for-byte).
// Usage: node apply_t1348.mjs --repo <data worktree> --record <frozen_t1348.json> --mode freeze|dry-run|apply [--out <dir for the dry-run outputs>]
//   freeze  : detect (the TL's detector logic) and write the pairs into the record (pairs, counts); used once, before the go.
//   dry-run : checks everything, writes the outputs under --out (laid out as the targets), changes nothing in the repo.
//   apply   : the same checks, then writes the outputs over the files. Refuses on any mismatch; writes nothing then.
import fs from 'fs';
import path from 'path';
import crypto from 'crypto';

const args = Object.fromEntries(process.argv.slice(2).reduce((a, v, i, all) => (v.startsWith('--') ? [...a, [v.slice(2), all[i + 1]]] : a), []));
const repo = args.repo, recPath = args.record, mode = args.mode, outDir = args.out;
if (!repo || !recPath || !['freeze', 'dry-run', 'apply'].includes(mode)) { console.error('usage: --repo --record --mode freeze|dry-run|apply [--out]'); process.exit(2); }
const FIELDS = ['confidence_history', 'priority_history', 'operationality_history'];
const sha = (s) => crypto.createHash('sha256').update(s).digest('hex');
const canon = (o) => JSON.stringify(o, null, 2) + '\n';
const taxDir = path.join(repo, 'taxonomy', 'Origin');
const isObj = (v) => v !== null && typeof v === 'object' && !Array.isArray(v);

function detect() {
  const pairs = [];
  for (const f of fs.readdirSync(taxDir).filter((x) => x.endsWith('.json')).sort()) {
    let d; try { d = JSON.parse(fs.readFileSync(path.join(taxDir, f), 'utf8')); } catch { continue; }
    for (const n of Array.isArray(d.nodes) ? d.nodes : []) for (const k of FIELDS) {
      const v = n[k]; if (v != null && !Array.isArray(v)) pairs.push({ file: `taxonomy/Origin/${f}`, id: n.id, field: k, value_sha256: sha(JSON.stringify(v)), value_type: typeof v });
    }
  }
  return pairs;
}

if (mode === 'freeze') {
  const pairs = detect();
  const rec = fs.existsSync(recPath) ? JSON.parse(fs.readFileSync(recPath, 'utf8')) : {};
  rec.pairs = pairs; rec.counts = { pairs: pairs.length, nodes: new Set(pairs.map((p) => p.file + '|' + p.id)).size, by_field: Object.fromEntries(FIELDS.map((k) => [k, pairs.filter((p) => p.field === k).length])) };
  fs.writeFileSync(recPath, JSON.stringify(rec, null, 1) + '\n');
  console.log(JSON.stringify(rec.counts)); process.exit(0);
}

const rec = JSON.parse(fs.readFileSync(recPath, 'utf8'));
const bad = [];
const byFile = {};
for (const p of rec.pairs) (byFile[p.file] ??= []).push(p);
const outputs = {}; let wraps = 0;
for (const [file, ps] of Object.entries(byFile)) {
  const raw = fs.readFileSync(path.join(repo, file), 'utf8');
  if (raw.includes('\r')) bad.push(`${file}: CRLF in input`);
  const doc = JSON.parse(raw);
  if (canon(doc) !== raw) { bad.push(`${file}: input does not round-trip through the canonical serializer`); continue; }
  const want = rec.files?.[file];
  if (want && sha(raw) !== want.pre_sha256) bad.push(`${file}: pre_sha256 differs (${sha(raw)})`);
  const byId = new Map(); for (const n of doc.nodes) { if (byId.has(n.id)) bad.push(`${file}: duplicate id ${n.id}`); byId.set(n.id, n); }
  for (const p of ps) {
    const n = byId.get(p.id);
    if (!n) { bad.push(`${file}: node ${p.id} not found`); continue; }
    const v = n[p.field];
    if (!isObj(v)) { bad.push(`${file}: ${p.id}.${p.field} is not a single object any more`); continue; }
    if (sha(JSON.stringify(v)) !== p.value_sha256) { bad.push(`${file}: ${p.id}.${p.field} value differs from the frozen hash`); continue; }
    n[p.field] = [v]; wraps++;   // the same object inside, nothing else touched; key order within the node is unchanged
  }
  outputs[file] = canon(doc);
  // 0 collateral: everything except the pairs is deep-equal to the input
  const before = JSON.parse(raw); const after = JSON.parse(outputs[file]);
  for (const p of ps) { const nb = before.nodes.find((n) => n.id === p.id), na = after.nodes.find((n) => n.id === p.id); if (JSON.stringify(na[p.field]) !== JSON.stringify([nb[p.field]])) bad.push(`${file}: ${p.id}.${p.field} is not exactly [old]`); delete nb[p.field]; delete na[p.field]; }
  if (JSON.stringify(before) !== JSON.stringify(after)) bad.push(`${file}: collateral change outside the frozen pairs`);
}
if (wraps !== rec.pairs.length) bad.push(`wraps ${wraps} != frozen pairs ${rec.pairs.length}`);
// no single-object history left in the OUTPUT of any touched file
for (const [file, out] of Object.entries(outputs)) for (const n of JSON.parse(out).nodes) for (const k of FIELDS) if (n[k] != null && !Array.isArray(n[k])) bad.push(`${file}: ${n.id}.${k} still not an array`);
if (rec.files) for (const [file, out] of Object.entries(outputs)) if (rec.files[file] && sha(out) !== rec.files[file].output_sha256) bad.push(`${file}: output_sha256 differs (${sha(out)})`);
console.log(`pairs ${rec.pairs.length} wraps ${wraps} files ${Object.keys(outputs).length} problems ${bad.length}`);
for (const b of bad) console.log('  ', b);
if (bad.length) process.exit(1);
if (mode === 'dry-run') {
  if (!outDir) { console.error('dry-run needs --out'); process.exit(2); }
  const hashes = {};
  for (const [file, out] of Object.entries(outputs)) { const o = path.join(outDir, file); fs.mkdirSync(path.dirname(o), { recursive: true }); fs.writeFileSync(o, out); hashes[file] = { pre_sha256: sha(fs.readFileSync(path.join(repo, file), 'utf8')), output_sha256: sha(out) }; }
  console.log(JSON.stringify(hashes, null, 1));
} else {
  for (const [file, out] of Object.entries(outputs)) fs.writeFileSync(path.join(repo, file), out);
  console.log('wrote', Object.keys(outputs).length);
}
