"""Push-side check for summaries that lost their content (t/2947).

WHY
  f8d25607 (2026-12-17) put back 25 summaries that had been excluded as degraded (22 with no key
  points). Nothing reported it for six days.

WHAT IT EVALUATES
  The two ENDS of the pushed range, so a file changed twice in one push is judged once. For each
  summaries/*.json that differs between them: key points (summed over camps) or factual claims going
  from some to none is a FINDING. A new summary with no key points has no 'before' and is a NOTICE.
  A deleted summary is not judged here.

CANNOT-EVALUATE IS A FINDING, NOT A PASS
  A missing, all-zero or unfetchable `before`, or a new version that does not parse, is reported.

Usage:
  python3 .github/scripts/summary_degradation_push_check.py --before <sha> --after <sha> [--repo <path>]
Exit: 0 = no findings; 1 = findings or could not evaluate; 2 = git error.
"""

import argparse
import json
import os
import subprocess
import sys

OWN_REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
ZERO = "0" * 40


def counts(doc):
    """-> (key_points, factual_claims), or None when `doc` is not a summary object."""
    if not isinstance(doc, dict):
        return None
    camps = doc.get("pov_summaries")
    points = 0
    if isinstance(camps, dict):
        for camp in camps.values():
            if isinstance(camp, dict):
                points += sum(1 for p in (camp.get("key_points") or []) if p is not None)
    claims = sum(1 for c in (doc.get("factual_claims") or []) if c is not None)
    return points, claims


def judge(path, before, after):
    """Pure. `before`/`after` are ('absent'|'unreadable'|'bad'|'ok', counts). -> (finding or None, notice or None)."""
    for side, state in (("old", before[0]), ("new", after[0])):
        if state == "unreadable":
            return f"{path}: COULD NOT EVALUATE, git could not read the {side} version", None
    if after[0] == "absent":
        return None, None
    if after[0] == "bad":
        return f"{path}: COULD NOT EVALUATE, the new version does not parse", None
    points, claims = after[1]
    if before[0] == "absent":
        return None, None if points else f"{path}: new summary with no key points"
    if before[0] == "bad":
        return None, f"{path}: the old version does not parse, so nothing to compare with"
    old_points, old_claims = before[1]
    lost = []
    if old_points and not points:
        lost.append(f"key points {old_points} -> 0")
    if old_claims and not claims:
        lost.append(f"factual claims {old_claims} -> 0")
    return (f"{path}: {', '.join(lost)}" if lost else None), None


def git(repo, *args):
    return subprocess.run(["git", "-C", repo, *args], capture_output=True, text=True,
                          encoding="utf-8", errors="replace")


def read(repo, rev, path):
    # ls-tree separates "not in that commit" from "git could not read it": only the first is a pass.
    listed = git(repo, "ls-tree", "--name-only", rev, "--", path)
    if listed.returncode != 0:
        return "unreadable", None
    if not listed.stdout.strip():
        return "absent", None
    r = git(repo, "show", f"{rev}:{path}")
    if r.returncode != 0:
        return "unreadable", None
    try:
        # BOM-tolerant: PowerShell writers have emitted a UTF-8 BOM.
        found = counts(json.loads(r.stdout.lstrip("\ufeff")))
    except json.JSONDecodeError:
        found = None
    return ("bad", None) if found is None else ("ok", found)


def check_range(repo, before, after):
    """-> (findings, notices, files_evaluated)."""
    if git(repo, "cat-file", "-e", f"{after}^{{commit}}").returncode != 0:
        raise RuntimeError(f"after-SHA {after} is not in this clone")
    if not before or before == ZERO:
        return ["COULD NOT EVALUATE: no before-SHA for this push"], [], 0
    if git(repo, "cat-file", "-e", f"{before}^{{commit}}").returncode != 0:
        return [f"COULD NOT EVALUATE: before-SHA {before[:8]} is not fetchable"], [], 0
    diff = git(repo, "diff", "--name-only", "--no-renames", "-z", before, after, "--", "summaries")
    if diff.returncode != 0:
        raise RuntimeError(f"git diff failed: {diff.stderr.strip()}")
    paths = [p for p in diff.stdout.split("\0") if p.endswith(".json") and p.count("/") == 1]
    findings, notices = [], []
    for path in paths:
        finding, notice = judge(path, read(repo, before, path), read(repo, after, path))
        if finding:
            findings.append(finding)
        if notice:
            notices.append(notice)
    return findings, notices, len(paths)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("--before", default="")
    ap.add_argument("--after", required=True)
    ap.add_argument("--repo", default=OWN_REPO)
    a = ap.parse_args(argv)
    try:
        findings, notices, n = check_range(a.repo, a.before.strip(), a.after.strip())
    except RuntimeError as e:
        print(f"::error::summary degradation check could not run: {e}")
        return 2
    lines = ["## Summary degradation push check (t/2947, report-only)",
             f"Range `{(a.before or ZERO)[:8]}..{a.after[:8]}`: {n} changed summary file(s) compared.",
             f"Findings: {len(findings)}. Notices: {len(notices)}."]
    lines += [f"- {f}" for f in findings]
    lines += [f"- note: {x}" for x in notices]
    for f in findings:
        print(f"::warning::{f}")
    for x in notices:
        print(f"::notice::{x}")
    summary = "\n".join(lines)
    print(summary)
    step_summary = os.environ.get("GITHUB_STEP_SUMMARY")
    if step_summary:
        with open(step_summary, "a", encoding="utf-8") as fh:
            fh.write(summary + "\n")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
