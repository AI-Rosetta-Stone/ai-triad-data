"""Tests for summary_degradation_push_check.py (t/2947), on a throwaway git repo."""

import json
import os
import subprocess
import tempfile
import unittest
from unittest import mock

import summary_degradation_push_check as check


def doc(points=1, claims=1):
    return {"pov_summaries": {"safetyist": {"key_points": [{"point": "p"}] * points}},
            "factual_claims": [{"claim": "c"}] * claims}


class RangeTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.repo = self.tmp.name
        self.git("init", "-q")
        os.makedirs(os.path.join(self.repo, "summaries"))

    def tearDown(self):
        self.tmp.cleanup()

    def git(self, *args):
        env = dict(os.environ, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@example.invalid",
                   GIT_COMMITTER_NAME="t", GIT_COMMITTER_EMAIL="t@example.invalid")
        return subprocess.run(["git", "-C", self.repo, "-c", "core.hooksPath=/dev/null", *args],
                              check=True, capture_output=True, text=True, env=env).stdout.strip()

    def commit(self, **files):
        for name, value in files.items():
            path = os.path.join(self.repo, "summaries", f"{name}.json")
            if value is None:
                os.remove(path)
                continue
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(value if isinstance(value, str) else json.dumps(value))
        self.git("add", "--", "summaries")
        self.git("commit", "-q", "--allow-empty", "-m", "c")
        return self.git("rev-parse", "HEAD")

    def run_range(self, before, after):
        return check.check_range(self.repo, before, after)

    def test_losing_key_points_or_claims_is_a_finding(self):
        before = self.commit(a=doc(), b=doc(), c=doc(), d=doc())
        after = self.commit(a=doc(points=0), b=doc(claims=0), c=doc(points=2, claims=2), d=None)
        findings, notices, n = self.run_range(before, after)
        self.assertEqual(sorted(findings), ["summaries/a.json: key points 1 -> 0",
                                            "summaries/b.json: factual claims 1 -> 0"])
        self.assertEqual((notices, n), ([], 4))

    def test_only_the_ends_of_the_range_are_compared(self):
        before = self.commit(a=doc())
        self.commit(a=doc(points=0, claims=0))
        after = self.commit(a=doc(points=3))
        self.assertEqual(self.run_range(before, after)[0], [])

    def test_new_empty_summary_is_a_notice_not_a_finding(self):
        before = self.commit()
        after = self.commit(n=doc(points=0))
        findings, notices, _ = self.run_range(before, after)
        self.assertEqual((findings, notices), ([], ["summaries/n.json: new summary with no key points"]))

    def test_bom_is_read_and_an_unparseable_new_version_is_a_finding(self):
        before = self.commit(a="\ufeff" + json.dumps(doc()), b=doc())
        after = self.commit(a=doc(points=0), b="{")
        self.assertEqual(len(self.run_range(before, after)[0]), 2)

    def test_no_before_sha_could_not_evaluate_never_passes(self):
        after = self.commit(a=doc())
        for before in ("", check.ZERO, "1" * 40):
            findings, _, _ = self.run_range(before, after)
            self.assertIn("COULD NOT EVALUATE", findings[0])
            self.assertEqual(check.main(["--before", before, "--after", after, "--repo", self.repo]), 1)

    def test_a_failed_git_read_is_a_finding_not_an_absence(self):
        before = self.commit(a=doc())
        after = self.commit(a=doc(points=2))
        real = check.git
        for failing in ("show", "ls-tree"):
            def broken(repo, *args, failing=failing):
                if args[0] == failing:
                    return subprocess.CompletedProcess(args, 128, "", "fatal: unable to read object")
                return real(repo, *args)
            with mock.patch.object(check, "git", broken):
                findings = self.run_range(before, after)[0]
            self.assertEqual(findings, ["summaries/a.json: COULD NOT EVALUATE, git could not read the old version"])


if __name__ == "__main__":
    unittest.main()
