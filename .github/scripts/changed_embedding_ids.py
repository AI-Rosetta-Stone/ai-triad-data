#!/usr/bin/env python3
"""Ids whose embedded content changed between two commits (research t/1457).

Feeds `embed_taxonomy.py update --ids-from-file` in embeddings-regen.yml. An id is listed when its record
was added, removed, or differs in ANY field between BEFORE and AFTER (a superset of what the embedding reads,
which is safe: re-encoding an unchanged text gives the same vector, and `update` rewrites only the named
entries). Sources, the same ones `embed_taxonomy.py generate` embeds:

  taxonomy/Origin/<pov>.json      top-level `nodes` list, key `id`   (every Origin file with a `nodes` list,
                                  except the files generate skips, and .bak copies)
  taxonomy/Origin/policy_actions.json   `policies`, key `id`
  conflicts/conflicts.json        `conflicts`, key `claim_id`

FAIL CLOSED: a source file that exists at AFTER but cannot be read or parsed exits 2 (the workflow then fails
and raises an issue) rather than yielding "no change". A file absent at BEFORE counts as all-added; a file
absent at AFTER counts as all-removed.

RANGE (Quality, ai-triad-data#129): the workflow does NOT use the push event's before..after. GitHub keeps one running and
one pending run per concurrency group, so a third push cancels the pending one and its range would be lost with no signal.
`--auto-range <tip>` instead takes BEFORE as the last commit that touched taxonomy/Origin/embeddings.json and AFTER as
the tip, so every run covers every edit not yet encoded; if that commit carries an `Embeddings-covers: <sha>` trailer (the commit-back writes one: the tip its encode started from) the range starts at that sha instead, so an edit pushed DURING a run and rebased under the commit-back is still covered; a cancelled run's edits are picked up by the next one. The bot's
own commit-back touches embeddings.json, which resets the range. Consequence: the first run after this workflow lands
also re-encodes anything edited since embeddings.json was last committed (self-healing, not an error). FAIL CLOSED if
embeddings.json has no commit at all.

Usage: changed_embedding_ids.py <before-sha> <after-sha> [--repo DIR] [--out FILE]
       changed_embedding_ids.py --auto-range <tip> [--repo DIR] [--out FILE]
Exit 0 ids written (possibly none) | 2 unreadable source or git failure.
"""
import argparse
import json
import re
import subprocess
import sys

# Mirrors embed_taxonomy.py SKIP_FILES (files in taxonomy/Origin that are not node files).
SKIP_FILES = {
    "embeddings.json", "edges.json", "policy_actions.json", "lineage_categories.json",
    "_archived_edges.json", "interpretation_embeddings.json", "entity_extraction_log.json",
}
POLICIES = "taxonomy/Origin/policy_actions.json"
CONFLICTS = "conflicts/conflicts.json"


def git(repo, *args):
    # bytes, decoded as UTF-8 by the callers: text=True would use the locale codec (cp1252 on Windows) and corrupt or crash on non-ASCII JSON
    return subprocess.run(["git", "-C", repo, *args], capture_output=True)


def list_files(repo, rev, prefix):
    r = git(repo, "ls-tree", "-r", "--name-only", rev, "--", prefix)
    if r.returncode != 0:
        raise RuntimeError(f"git ls-tree {rev} {prefix} failed: {r.stderr.decode('utf-8', 'replace').strip()}")
    return [p for p in r.stdout.decode("utf-8").splitlines() if p]


def read_json(repo, rev, path):
    """Parsed JSON at rev:path, or None when the path does not exist at rev."""
    probe = git(repo, "cat-file", "-e", f"{rev}:{path}")
    if probe.returncode != 0:
        return None
    r = git(repo, "show", f"{rev}:{path}")
    if r.returncode != 0:
        raise RuntimeError(f"git show {rev}:{path} failed: {r.stderr.decode('utf-8', 'replace').strip()}")
    try:
        return json.loads(r.stdout.decode("utf-8"))
    except ValueError as e:  # includes UnicodeDecodeError and JSONDecodeError
        raise RuntimeError(f"{rev}:{path} is not valid JSON: {e}")


def records(doc, key, id_key):
    if doc is None:
        return {}
    items = doc.get(key) if isinstance(doc, dict) else None
    if not isinstance(items, list):
        return {}
    return {str(i[id_key]): i for i in items if isinstance(i, dict) and i.get(id_key) is not None}


def node_files(repo, rev):
    out = []
    for p in list_files(repo, rev, "taxonomy/Origin/"):
        name = p.rsplit("/", 1)[-1]
        if "/" in p[len("taxonomy/Origin/"):] or not name.endswith(".json") or name in SKIP_FILES:
            continue
        out.append(p)
    return out


def changed_ids(repo, before, after):
    sources = []  # (path, list key, id key)
    paths = set(node_files(repo, before)) | set(node_files(repo, after))
    for p in sorted(paths):
        sources.append((p, "nodes", "id"))
    sources.append((POLICIES, "policies", "id"))
    sources.append((CONFLICTS, "conflicts", "claim_id"))
    ids = set()
    for path, key, id_key in sources:
        b = records(read_json(repo, before, path), key, id_key)
        a = records(read_json(repo, after, path), key, id_key)
        for i in set(a) | set(b):
            if a.get(i) != b.get(i):
                ids.add(i)
    return sorted(ids)


EMBEDDINGS = "taxonomy/Origin/embeddings.json"


def last_embeddings_commit(repo, tip):
    r = git(repo, "log", "-1", "--format=%H", tip, "--", EMBEDDINGS)
    if r.returncode != 0:
        raise RuntimeError(f"git log {tip} -- {EMBEDDINGS} failed: {r.stderr.decode('utf-8', 'replace').strip()}")
    sha = r.stdout.decode("utf-8").strip()
    if not sha:
        raise RuntimeError(f"no commit up to {tip} touches {EMBEDDINGS}; cannot choose the range (run embed_taxonomy.py generate and commit it first)")
    # The bot's commit-back names the tip its encode STARTED from. Rebased under later edits (a push landed during the
    # run), the commit itself sits AFTER those edits, so using it as the base would skip them (Quality, #129).
    m = git(repo, "log", "-1", "--format=%B", sha)
    if m.returncode != 0:
        raise RuntimeError(f"git log {sha} failed: {m.stderr.decode('utf-8', 'replace').strip()}")
    covers = re.findall(r"(?m)^Embeddings-covers:[ 	]*([0-9a-f]{40})[ 	]*$", m.stdout.decode("utf-8", "replace"))
    if not covers:
        return sha  # a manual generate commit, or a commit-back from before this trailer existed
    if git(repo, "cat-file", "-e", f"{covers[-1]}^{{commit}}").returncode != 0:
        raise RuntimeError(f"{sha[:9]} says Embeddings-covers: {covers[-1]}, which is not a commit here (history rewritten?); cannot choose the range")
    return covers[-1]


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("before", nargs="?")
    ap.add_argument("after", nargs="?")
    ap.add_argument("--auto-range", metavar="TIP", default=None)
    ap.add_argument("--repo", default=".")
    ap.add_argument("--out", default=None)
    args = ap.parse_args(argv)
    if args.auto_range is None and not (args.before and args.after):
        ap.error("give <before> <after>, or --auto-range <tip>")
    try:
        if args.auto_range is not None:
            before, after = last_embeddings_commit(args.repo, args.auto_range), args.auto_range
            print(f"changed_embedding_ids: range {before[:9]}..{after[:9]} (last commit touching embeddings.json .. tip)", file=sys.stderr)
        else:
            before, after = args.before, args.after
        ids = changed_ids(args.repo, before, after)
    except RuntimeError as e:
        print(f"::error::changed_embedding_ids: {e}", file=sys.stderr)
        return 2
    text = "".join(i + "\n" for i in ids)
    if args.out:
        with open(args.out, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
    else:
        sys.stdout.write(text)
    print(f"changed_embedding_ids: {len(ids)} id(s)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
