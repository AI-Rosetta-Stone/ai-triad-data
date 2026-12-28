// Self-test of the topic-manifest check (t/2032). Runs under tsx from the pinned platform checkout:
//   PLATFORM_DIR=platform platform/node_modules/.bin/tsx --test .github/scripts/topic-manifest-check.test.mjs
// The platform's own vectors (lib/topic/__fixtures__/topic-manifest-cases.json) and the AI-pack fixture come from that same checkout.
import { test } from 'node:test';
import assert from 'node:assert/strict';
import crypto from 'node:crypto';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { execFileSync, spawnSync } from 'node:child_process';
import { pathToFileURL } from 'node:url';
import { BUMP, checkRepo, kindAtHead, namedFiles } from './topic-manifest-check.mjs';

const PLATFORM = path.resolve(process.env.PLATFORM_DIR || 'platform');
const SCRIPT = path.resolve(path.dirname(new URL(import.meta.url).pathname.replace(/^\/([A-Za-z]:)/, '$1')), 'topic-manifest-check.mjs');
const { parseTopicManifestResult: parse } = await import(pathToFileURL(path.join(PLATFORM, 'lib/topic/parse.ts')).href);
const FIXTURE_FILE = path.join(PLATFORM, 'lib/topic/__fixtures__/ai-pack-topic.json');
const FIXTURE = JSON.parse(fs.readFileSync(FIXTURE_FILE, 'utf8'));
const VECTORS = JSON.parse(fs.readFileSync(path.join(PLATFORM, 'lib/topic/__fixtures__/topic-manifest-cases.json'), 'utf8')).cases;
const clone = (o) => JSON.parse(JSON.stringify(o));

function gitRepo(files, { symlinks = {} } = {}) {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'tmc-'));
  const g = (...a) => execFileSync('git', ['-C', dir, ...a], { stdio: 'pipe' });
  g('init', '-q', '-b', 'main'); g('config', 'user.email', 't@example.invalid'); g('config', 'user.name', 't'); g('config', 'commit.gpgsign', 'false'); g('config', 'core.symlinks', 'true');
  for (const [p, c] of Object.entries(files)) { fs.mkdirSync(path.dirname(path.join(dir, p)), { recursive: true }); fs.writeFileSync(path.join(dir, p), typeof c === 'string' ? c : JSON.stringify(c)); }
  g('add', '-A');
  for (const [p, target] of Object.entries(symlinks)) { // a symlink entry written straight into the index, so the test also runs where the OS cannot create symlinks
    const blob = execFileSync('git', ['-C', dir, 'hash-object', '-w', '--stdin'], { input: target }).toString().trim();
    g('update-index', '--add', '--cacheinfo', `120000,${blob},${p}`);
  }
  g('commit', '-q', '--allow-empty', '-m', 'x');
  return dir;
}
const rm = (d) => fs.rmSync(d, { recursive: true, force: true });
const taxFiles = (m) => Object.fromEntries(namedFiles(m).required.map((f) => [f.path, '{}']));
const personaFiles = (m) => Object.fromEntries(namedFiles(m).personas.map((f) => [f.path, '{}']));
function run(files, opts) { const d = gitRepo(files, opts); try { return checkRepo({ repo: d, parse }); } finally { rm(d); } }
const text = (r) => r.lines.join('\n');

test('the pinned platform fixture is the file t/1963 writes (sha256 ed1bf27b...2014): the check must pass it', () => {
  assert.equal(crypto.createHash('sha256').update(fs.readFileSync(FIXTURE_FILE)).digest('hex'), 'ed1bf27b82847d5e14f4153cecffdfc62330580e112bb54c5c67b6ce684f2014');
  const r = run({ 'topic.json': FIXTURE, ...taxFiles(FIXTURE) });
  assert.equal(r.exit, 0, text(r));
  assert.match(text(r), /PASS topic\.json is a valid topic manifest and names every required file/);
});

test('an ABSENT topic.json passes with a notice (undoing t/1963 is deleting the file)', () => {
  const r = run({ 'README.md': 'x' });
  assert.equal(r.exit, 0); assert.match(text(r), /NOTICE no topic\.json at the repository root/);
});

// t/2753: the fixture names no wording or intro file, so these add both.
const FULL = clone(FIXTURE);
FULL.topic.framing.examples = 'wording/wording.json';
FULL.topic.intro = 'wording/intro.json';

test('every persona file, the wording file and the intro file are required: dropping each of the seven fails and names it', () => {
  const all = taxFiles(FULL);
  const content = Object.keys(all).filter((p) => p.startsWith('personas/') || p.startsWith('wording/'));
  assert.equal(content.length, 7, content.join(', '));
  assert.equal(run({ 'topic.json': FULL, ...all }).exit, 0);
  for (const missing of content) {
    const files = { ...all }; delete files[missing];
    const r = run({ 'topic.json': FULL, ...files });
    assert.equal(r.exit, 1, `${missing}\n${text(r)}`);
    assert.ok(text(r).includes(`FAIL required file ${missing}`) && text(r).includes('does not exist'), text(r));
  }
});

test('a manifest without topic.framing.examples and topic.intro does not require them', () => {
  const m = clone(FIXTURE); delete m.topic.framing.examples; delete m.topic.intro;
  const r = run({ 'topic.json': m, ...taxFiles(m) });
  assert.equal(r.exit, 0, text(r));
  assert.doesNotMatch(text(r), /wording|intro/);
});

test('a link or a folder in place of a persona, wording or intro file fails', () => {
  for (const p of [FULL.camps[0].persona, FULL.topic.framing.examples, FULL.topic.intro]) {
    const files = taxFiles(FULL); delete files[p];
    const link = run({ 'topic.json': FULL, ...files }, { symlinks: { [p]: 'elsewhere.json' } });
    assert.equal(link.exit, 1, text(link)); assert.ok(text(link).includes(`FAIL required file ${p}`) && text(link).includes('symbolic link'), text(link));
    const dir = run({ 'topic.json': FULL, ...files, [`${p}/inner.json`]: '{}' });
    assert.equal(dir.exit, 1, text(dir)); assert.ok(text(dir).includes(`FAIL required file ${p}`) && text(dir).includes('directory'), text(dir));
  }
});

test('situations.fallbackFile is never required: the fixture names one and it is absent from the pack, and it still passes', () => {
  assert.ok(FIXTURE.situations.fallbackFile);
  const files = taxFiles(FIXTURE); delete files[`taxonomy/Origin/${FIXTURE.situations.fallbackFile}`];
  const r = run({ 'topic.json': FIXTURE, ...files });
  assert.equal(r.exit, 0, text(r)); assert.match(text(r), /fallbackFile .* is never required/);
});

test('every REQUIRED file is required: dropping each camp file, the situations file and the policy-actions file fails and names the file', () => {
  const all = taxFiles(FIXTURE);
  const names = Object.keys(all);
  assert.ok(names.length >= 5, 'three camp files, situations, policy actions');
  for (const missing of names) {
    const files = { ...all }; delete files[missing];
    const r = run({ 'topic.json': FIXTURE, ...files });
    assert.equal(r.exit, 1, `${missing}\n${text(r)}`);
    assert.ok(text(r).includes(`FAIL required file ${missing} `), text(r));
  }
});

test('the policy-actions file is required only while the module is enabled (file names written out, not derived from the code under test)', () => {
  const m = clone(FIXTURE); m.modules.policyActions = { enabled: false };
  const base = { 'taxonomy/Origin/accelerationist.json': '{}', 'taxonomy/Origin/safetyist.json': '{}', 'taxonomy/Origin/skeptic.json': '{}', 'taxonomy/Origin/situations.json': '{}',
    'personas/accelerationist.soul.json': '{}', 'personas/safetyist.soul.json': '{}', 'personas/skeptic.soul.json': '{}', 'personas/skeptic.critical.soul.json': '{}', 'personas/skeptic.institutional.soul.json': '{}' };
  const off = run({ 'topic.json': m, ...base });
  assert.equal(off.exit, 0, text(off)); assert.doesNotMatch(text(off), /undefined|policy_actions/);
  const on = run({ 'topic.json': FIXTURE, ...base });
  assert.equal(on.exit, 1); assert.match(text(on), /FAIL required file taxonomy\/Origin\/policy_actions\.json \(modules\.policyActions\.file\) does not exist/);
});

test('a required file that is a symbolic link or a directory fails (it must be a regular file in the commit)', () => {
  const files = taxFiles(FIXTURE); const target = 'taxonomy/Origin/skeptic.json'; delete files[target];
  const link = run({ 'topic.json': FIXTURE, ...files }, { symlinks: { [target]: '../../elsewhere.json' } });
  assert.equal(link.exit, 1); assert.match(text(link), /skeptic\.json .*is a symbolic link/);
  const dirFiles = { ...files, [`${target}/inner.json`]: '{}' };
  const dir = run({ 'topic.json': FIXTURE, ...dirFiles });
  assert.equal(dir.exit, 1); assert.match(text(dir), /skeptic\.json .*is a directory or submodule/);
});

test('a topic.json that is not JSON, is empty, or is a symbolic link fails closed', () => {
  assert.equal(run({ 'topic.json': '{ not json' }).exit, 1);
  assert.match(text(run({ 'topic.json': '' })), /not valid JSON/);
  const r = run({ 'README.md': 'x' }, { symlinks: { 'topic.json': 'README.md' } });
  assert.equal(r.exit, 1); assert.match(text(r), /symbolic link/);
});

test('a packFormat NEWER than the pinned platform fails loudly and says to bump the pinned platform commit', () => {
  const m = clone(FIXTURE); m.packFormat = 2;
  const r = run({ 'topic.json': m, ...taxFiles(FIXTURE) });
  assert.equal(r.exit, 1);
  assert.match(text(r), /\[pack_format_newer\]/); assert.ok(text(r).includes(BUMP), text(r));
});

test('a duplicate camp key, a bad version and a missing licence each fail with the platform parser code (not a copy of its rules)', () => {
  const dup = clone(FIXTURE); dup.camps[1].key = dup.camps[0].key;
  assert.match(text(run({ 'topic.json': dup, ...taxFiles(FIXTURE) })), /\[camp_key_duplicate\]/);
  const ver = clone(FIXTURE); ver.packFormat = 0;
  assert.match(text(run({ 'topic.json': ver, ...taxFiles(FIXTURE) })), /\[pack_format_invalid\]/);
  const lic = clone(FIXTURE); delete lic.license;
  const r = run({ 'topic.json': lic, ...taxFiles(FIXTURE) });
  assert.equal(r.exit, 1); assert.match(text(r), /\[schema_invalid\] at license/);
});

test('the platform vectors: every valid case passes once its files exist, every invalid case fails with ITS error code', () => {
  assert.ok(VECTORS.length >= 50);
  for (const c of VECTORS) {
    if (c.valid) {
      const parsed = parse(c.manifest); assert.ok(parsed.ok, c.name);
      const r = run({ 'topic.json': JSON.stringify(c.manifest), ...taxFiles(parsed.manifest) });
      assert.equal(r.exit, 0, `${c.name}\n${text(r)}`);
    } else {
      const r = run({ 'topic.json': JSON.stringify(c.manifest) });
      assert.equal(r.exit, 1, c.name); assert.ok(text(r).includes(`[${c.errorCode}]`), `${c.name}: ${text(r)}`);
    }
  }
});

test('an unreadable gate is UNREADABLE (exit 2), not a pass: git failing, or the parser throwing', () => {
  const d = gitRepo({ 'topic.json': FIXTURE, ...taxFiles(FIXTURE) });
  try {
    const boom = checkRepo({ repo: d, parse: () => { throw new Error('boom'); } });
    assert.equal(boom.exit, 2); assert.match(text(boom), /UNREADABLE the platform parser threw: boom/);
    const noGit = checkRepo({ repo: path.join(d, 'nope'), parse });
    assert.equal(noGit.exit, 2); assert.match(text(noGit), /UNREADABLE/);
    assert.throws(() => kindAtHead(path.join(d, 'nope'), 'x'), /git ls-tree/);
  } finally { rm(d); }
});

test('the CLI: exit 0 on a good pack, 1 on a bad one, 2 when the platform checkout is missing; it prints the verdict lines', () => {
  const good = gitRepo({ 'topic.json': FIXTURE, ...taxFiles(FIXTURE) });
  const bad = gitRepo({ 'topic.json': { packFormat: 2 } });
  try {
    const go = (repo, platform) => spawnSync(process.execPath, [...process.execArgv, SCRIPT, '--repo', repo, '--platform', platform], { encoding: 'utf8' });
    const a = go(good, PLATFORM); assert.equal(a.status, 0, a.stdout + a.stderr); assert.match(a.stdout, /PASS topic\.json is a valid/);
    const b = go(bad, PLATFORM); assert.equal(b.status, 1, b.stdout + b.stderr); assert.ok(b.stdout.includes(BUMP));
    const c = go(good, path.join(os.tmpdir(), 'no-such-platform-dir')); assert.equal(c.status, 2); assert.match(c.stdout, /UNREADABLE cannot load the platform parser/);
  } finally { rm(good); rm(bad); }
});
