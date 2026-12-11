// Topic-manifest check (t/2032, t/1965 Phase 1 G). Runs under tsx from the pinned platform checkout:
//   <platform>/node_modules/.bin/tsx .github/scripts/topic-manifest-check.mjs --repo . --platform platform
//
// WHAT: when `topic.json` exists at the data repo root it must be a VALID topic manifest, judged by the PLATFORM'S OWN parser
// (lib/topic/parse.ts at the pinned commit: the zod schema, the version table and the cross-field rules), and the pack
// must hold every file the manifest names that the platform needs to run it:
//   REQUIRED  taxonomyDir/<camp taxonomyFile> for every camp, taxonomyDir/<situations.file>, and taxonomyDir/<policyActions.file>
//             when policyActions is enabled. Missing, not a regular file or a symlink = FAIL.
//   REPORTED  every persona path (camps[].persona and variants[].persona): a missing one is a NOTICE 'expected from phase 3',
//             never a failure (phase 3 flips it to required, a later change).
//   IGNORED   situations.fallbackFile: never required.
// ABSENT topic.json = PASS with a notice, for ever: undoing t/1963 is deleting the file (Platform Architect, t/2032#2). When the
// file is present it must be valid: a parse error, an unreadable file, an unknown-newer packFormat or a missing required file is red.
//
// Files are looked up in the COMMIT (git cat-file / ls-tree), not the working tree, so the job can use a sparse, shallow checkout of
// the data repo. Verdict lines start with PASS, NOTICE, FAIL or UNREADABLE. Exit 0 = pass, 1 = FAIL, 2 = UNREADABLE (the gate itself
// could not read something: also red).
//
// Pure helpers are exported for the tests; the CLI only runs when this file is the entry point.

import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';
import { pathToFileURL } from 'node:url';

export const PHASE3 = 'expected from phase 3';
export const BUMP = 'bump the pinned platform commit';

/** PURE. The files a parsed manifest names, split by what the check does with them. Paths are repo-root relative, '/' separated. */
export function namedFiles(manifest) {
  const dir = manifest.topic?.taxonomyDir ?? '';
  const join = (name) => (dir ? `${dir}/${name}` : name);
  const required = [];
  for (const c of manifest.camps ?? []) required.push({ path: join(c.taxonomyFile), what: `camp ${c.key} taxonomyFile` });
  required.push({ path: join(manifest.situations.file), what: 'situations.file' });
  const pa = manifest.modules?.policyActions;
  if (pa && pa.enabled) required.push({ path: join(pa.file), what: 'modules.policyActions.file' });
  const personas = [];
  for (const c of manifest.camps ?? []) {
    personas.push({ path: c.persona, what: `camp ${c.key} persona` });
    for (const v of c.variants ?? []) personas.push({ path: v.persona, what: `camp ${c.key} variant ${v.id} persona` });
  }
  return { required, personas };
}

/** PURE. Verdict lines for a failed platform parse. A packFormat newer than the pin knows is a stale pin, not a bad pack, and says so. */
export function issueLines(issues) {
  const out = [];
  for (const i of issues.slice(0, 20)) {
    const where = i.path ? ` at ${i.path}` : '';
    out.push(`FAIL topic.json is not a valid topic manifest [${i.code}]${where}: ${i.message}`);
    if (i.code === 'pack_format_newer') out.push(`FAIL the pack's packFormat is newer than the pinned platform reads: ${BUMP} (PLATFORM_SHA in .github/workflows/topic-manifest-check.yml), or use an older pack`);
  }
  if (issues.length > 20) out.push(`FAIL ... and ${issues.length - 20} more problem(s)`);
  return out;
}

const git = (repo, args) => execFileSync('git', ['-C', repo, ...args], { encoding: 'utf8', stdio: ['ignore', 'pipe', 'pipe'], maxBuffer: 1 << 26 });

/** Impure. What `<path>` is at HEAD: 'file' (a regular blob), 'symlink', 'other' (a tree, a submodule) or 'missing'. Throws only when git itself fails. */
export function kindAtHead(repo, p) {
  let out;
  try { out = git(repo, ['ls-tree', '-z', 'HEAD', '--', p]); } catch (e) { throw new Error(`git ls-tree HEAD -- ${p}: ${String(e.stderr || e.message).trim()}`); }
  const rec = out.split('\0').filter(Boolean).find((r) => r.slice(r.indexOf('\t') + 1) === p);
  if (!rec) return 'missing';
  const mode = rec.slice(0, rec.indexOf(' '));
  if (mode === '120000') return 'symlink';
  if (mode === '100644' || mode === '100755') return 'file';
  return 'other';
}

/** Impure core: returns { exit, lines }. `parse` is the platform's parseTopicManifestResult. */
export function checkRepo({ repo, parse, kind = kindAtHead }) {
  const lines = [];
  let topicKind;
  try { topicKind = kind(repo, 'topic.json'); } catch (e) { return { exit: 2, lines: [`UNREADABLE ${e.message}`] }; }
  if (topicKind === 'missing') return { exit: 0, lines: ['NOTICE no topic.json at the repository root: nothing to check (the pack has no manifest yet, or t/1963 was undone); PASS'] };
  if (topicKind !== 'file') return { exit: 1, lines: [`FAIL topic.json is a ${topicKind === 'symlink' ? 'symbolic link' : 'directory or submodule'}, not a regular file`] };
  let text;
  try { text = git(repo, ['cat-file', 'blob', 'HEAD:topic.json']); } catch (e) { return { exit: 2, lines: [`UNREADABLE cannot read topic.json at HEAD: ${String(e.stderr || e.message).trim()}`] }; }
  let raw;
  try { raw = JSON.parse(text); } catch (e) { return { exit: 1, lines: [`FAIL topic.json is not valid JSON: ${e.message}`] }; }
  let result;
  try { result = parse(raw); } catch (e) { return { exit: 2, lines: [`UNREADABLE the platform parser threw: ${String(e.message).slice(0, 300)}`] }; }
  if (!result.ok) return { exit: 1, lines: issueLines(result.issues) };
  const { required, personas } = namedFiles(result.manifest);
  let failed = false;
  for (const f of required) {
    let k;
    try { k = kind(repo, f.path); } catch (e) { return { exit: 2, lines: [...lines, `UNREADABLE ${e.message}`] }; }
    if (k === 'file') { lines.push(`PASS ${f.path} exists (${f.what})`); continue; }
    failed = true;
    lines.push(`FAIL required file ${f.path} (${f.what}) ${k === 'missing' ? 'does not exist' : `is a ${k === 'symlink' ? 'symbolic link' : 'directory or submodule'}, not a regular file`}`);
  }
  for (const p of personas) {
    let k;
    try { k = kind(repo, p.path); } catch (e) { return { exit: 2, lines: [...lines, `UNREADABLE ${e.message}`] }; }
    lines.push(k === 'file' ? `PASS ${p.path} exists (${p.what})` : `NOTICE ${p.path} (${p.what}) is not there yet: ${PHASE3} (reported, not a failure)`);
  }
  if (result.manifest.situations.fallbackFile) lines.push(`NOTICE situations.fallbackFile ${result.manifest.situations.fallbackFile} is never required`);
  lines.push(failed ? 'FAIL topic.json names a required file that is missing' : 'PASS topic.json is a valid topic manifest and names every required file');
  return { exit: failed ? 1 : 0, lines };
}

async function main(argv) {
  const arg = (n, d) => { const i = argv.indexOf(n); return i >= 0 ? argv[i + 1] : d; };
  const repo = path.resolve(arg('--repo', '.'));
  const platform = path.resolve(arg('--platform', 'platform'));
  const parseFile = path.join(platform, 'lib', 'topic', 'parse.ts');
  let parse;
  try {
    if (!fs.existsSync(parseFile)) throw new Error(`${parseFile} is missing`);
    parse = (await import(pathToFileURL(parseFile).href)).parseTopicManifestResult;
    if (typeof parse !== 'function') throw new Error('parseTopicManifestResult is not exported');
  } catch (e) {
    console.log(`UNREADABLE cannot load the platform parser from the pinned checkout: ${String(e.message).slice(0, 300)}`);
    return 2;
  }
  const { exit, lines } = checkRepo({ repo, parse });
  const text = lines.join('\n');
  console.log(text);
  if (process.env.GITHUB_STEP_SUMMARY) fs.appendFileSync(process.env.GITHUB_STEP_SUMMARY, `### Topic manifest check\n\n\`\`\`\n${text}\n\`\`\`\n`);
  return exit;
}

if (process.argv[1] && pathToFileURL(path.resolve(process.argv[1])).href === import.meta.url) {
  main(process.argv.slice(2)).then((c) => process.exit(c), (e) => { console.log(`UNREADABLE ${e.message}`); process.exit(2); });
}
