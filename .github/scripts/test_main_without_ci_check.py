"""Fixtures for main_without_ci_check.py (t/4227).

Each arm builds a throwaway git repo so commits_in_range() is exercised against real git
history (not a stub), and drives classify_update() -- the pure decision -- with the
corresponding update/has_ci_run/acked_shas inputs. "Tested code == running code" (same
property test_node_removal_push_check.py states for its own fixtures).

Run: python3 .github/scripts/test_main_without_ci_check.py -v
"""

import io
import json
import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from datetime import datetime, timedelta, timezone
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import main_without_ci_check as m  # noqa: E402

BOT = m.BOT_AUTHOR_NAME
REGEN_MSG = "chore: regenerate source_index.json (t/3788)"


class Repo:
    def __init__(self):
        self.path = tempfile.mkdtemp(prefix="t4227-")
        self.git("init", "-q", "-b", "main")
        self.git("config", "commit.gpgsign", "false")

    def git(self, *args):
        r = subprocess.run(["git", "-C", self.path, *args], capture_output=True, text=True)
        if r.returncode != 0:
            raise RuntimeError(f"git {args}: {r.stderr}")
        return r.stdout.strip()

    def commit(self, author_name, message, filename="f.txt", content="x"):
        full = os.path.join(self.path, filename)
        with open(full, "a", encoding="utf-8") as fh:
            fh.write(content + "\n")
        self.git("add", filename)
        self.git(
            "-c", f"user.name={author_name}", "-c", "user.email=x@example.invalid",
            "commit", "-q", "-m", message,
        )
        return self.git("rev-parse", "HEAD")

    def cleanup(self):
        shutil.rmtree(self.path, ignore_errors=True)


class TestMainWithoutCi(unittest.TestCase):
    def setUp(self):
        self.repo = Repo()

    def tearDown(self):
        self.repo.cleanup()

    def test_1_bot_update_carries_non_bot_commit_flags(self):
        """Fixture 1: a bot ref-update whose range holds a non-bot commit -- the
        incident's exact shape (t/4064#10: 5debb042 -> 6115aa80 by the bot, carrying
        dd25058a/99ecc405/219a20ee, none of them bot-regen commits)."""
        before = self.repo.commit(BOT, REGEN_MSG)
        self.repo.commit("Jeffrey Snover", "feat(ci): single shared REGEN_INPUTS source")
        self.repo.commit(BOT, "ci-probe(t/4064): stray probe commit")
        after = self.repo.commit(BOT, REGEN_MSG)
        update = {"before": before, "after": after, "actor": BOT, "activity_type": "push"}
        commits = m.commits_in_range(before, after, cwd=self.repo.path)
        self.assertEqual(len(commits), 3)  # sanity: the fixture built what it meant to
        reason = m.classify_update(update, commits, has_ci_run=False, acked_shas=set())
        self.assertIsNotNone(reason)
        self.assertIn("non-bot-regen", reason)

    def test_2_bot_update_only_regen_commits_silent(self):
        """Fixture 2: a bot ref-update with only bot regen commits -- the ordinary,
        expected case -- stays silent."""
        before = self.repo.commit(BOT, REGEN_MSG)
        after = self.repo.commit(BOT, REGEN_MSG)
        update = {"before": before, "after": after, "actor": BOT, "activity_type": "push"}
        commits = m.commits_in_range(before, after, cwd=self.repo.path)
        self.assertEqual(len(commits), 1)
        reason = m.classify_update(update, commits, has_ci_run=False, acked_shas=set())
        self.assertIsNone(reason)

    def test_3_human_push_multi_commit_one_run_at_tip_silent(self):
        """Fixture 3 (Problem 1 from the TL review): a normal 3-commit human push that
        got one run at the tip must NOT be flagged -- this is what a per-commit
        headSha check got wrong in the first design."""
        before = self.repo.commit(BOT, REGEN_MSG)
        self.repo.commit("Jeffrey Snover", "feat: a")
        self.repo.commit("Jeffrey Snover", "feat: b")
        after = self.repo.commit("Jeffrey Snover", "feat: c")
        update = {"before": before, "after": after, "actor": "Jeffrey Snover", "activity_type": "push"}
        # Human actor: commits_in_range is not consulted by classify_update at all.
        reason = m.classify_update(update, commits=[], has_ci_run=True, acked_shas=set())
        self.assertIsNone(reason)

    def test_4_human_update_no_run_for_after_flags(self):
        """Fixture 4: a human ref-update with no push-event run for `after` -- CI never
        evaluated it."""
        before = self.repo.commit(BOT, REGEN_MSG)
        after = self.repo.commit("Jeffrey Snover", "feat: direct push, no CI run")
        update = {"before": before, "after": after, "actor": "Jeffrey Snover", "activity_type": "push"}
        reason = m.classify_update(update, commits=[], has_ci_run=False, acked_shas=set())
        self.assertIsNotNone(reason)
        self.assertIn("no push-event CI run", reason)

    def test_5_force_push_always_flags(self):
        """Fixture 5: activity_type force_push always flags, regardless of actor or
        whether a run exists for `after` -- it rewrites the history this script reasons
        about."""
        before = self.repo.commit(BOT, REGEN_MSG)
        after = self.repo.commit(BOT, REGEN_MSG)  # even an all-bot-regen range
        update = {"before": before, "after": after, "actor": BOT, "activity_type": "force_push"}
        reason = m.classify_update(update, commits=[], has_ci_run=True, acked_shas=set())
        self.assertIsNotNone(reason)
        self.assertIn("force-push", reason)

    def test_6_flagged_update_in_ack_file_silent(self):
        """Fixture 6: an update that would otherwise flag is silenced once its `after`
        SHA is in the ack file."""
        before = self.repo.commit(BOT, REGEN_MSG)
        after = self.repo.commit("Jeffrey Snover", "feat: direct push, acked after the fact")
        update = {"before": before, "after": after, "actor": "Jeffrey Snover", "activity_type": "push"}
        reason_unacked = m.classify_update(update, commits=[], has_ci_run=False, acked_shas=set())
        self.assertIsNotNone(reason_unacked)
        reason_acked = m.classify_update(update, commits=[], has_ci_run=False, acked_shas={after})
        self.assertIsNone(reason_acked)


EMB = "chore: re-encode 4 changed node embedding(s) (research t/1457)"
EMB_PATH = "taxonomy/Origin/embeddings.json"


def iso(minutes_ago):
    return (datetime.now(timezone.utc) - timedelta(minutes=minutes_ago)).strftime("%Y-%m-%dT%H:%M:%SZ")


def run_row(start, end, event="push", status="completed", conclusion="success"):
    return {"createdAt": iso(start), "updatedAt": iso(end), "event": event, "status": status, "conclusion": conclusion}


class TestEmbeddingsCommitBack(unittest.TestCase):
    """t/3041: the whole guard (main()) on real git history; only the GitHub replies are stood in."""

    def setUp(self):
        self.repo = Repo()
        os.makedirs(os.path.join(self.repo.path, "taxonomy", "Origin"))
        self.before = self.repo.commit(BOT, REGEN_MSG)

    def tearDown(self):
        self.repo.cleanup()

    def guard(self, after, runs, moved=10, run_list_error=None):
        def gh(args):
            if args[0] == "api":
                if "page=1" not in args:
                    return "[]"
                return json.dumps([{"before": self.before, "after": after, "actor": {"login": BOT},
                                    "activity_type": "push", "timestamp": iso(moved)}])
            if "--workflow" in args:
                self.assertIn("embeddings-regen.yml", args)
                self.assertIn("main", args)
                if run_list_error:
                    raise RuntimeError(run_list_error)
                return json.dumps(runs)
            return "[]"
        out = os.path.join(self.repo.path, "findings.json")
        argv = ["x", "--repo", "o/r", "--git-cwd", self.repo.path, "--findings-out", out]
        with mock.patch.object(m, "run_gh", gh), mock.patch.object(sys, "argv", argv), \
                redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            code = m.main()
        if code == 2:
            return code, None
        with open(out, encoding="utf-8") as fh:
            return code, json.load(fh)

    def test_the_commit_back_of_a_running_regeneration_is_silent(self):
        after = self.repo.commit(BOT, EMB, filename=EMB_PATH)
        for runs in ([run_row(14, 9)], [run_row(14, 9, event="workflow_dispatch")],
                     [run_row(14, 14, status="in_progress", conclusion="")]):
            self.assertEqual(self.guard(after, runs), (0, []), runs)

    def test_the_subject_alone_is_not_enough(self):
        after = self.repo.commit(BOT, EMB, filename=EMB_PATH)
        cases = {
            "no run": [],
            "a run that ended before main moved": [run_row(30, 20)],
            "a run that started after main moved": [run_row(5, 1)],
            "a failed run": [run_row(14, 9, conclusion="failure")],
            "a run for another event": [run_row(14, 9, event="pull_request")],
        }
        for name, runs in cases.items():
            code, findings = self.guard(after, runs)
            self.assertEqual((code, len(findings)), (1, 1), name)

    def test_any_other_file_flags(self):
        for name in ("taxonomy/Origin/accelerationist.json", "taxonomy/Origin/embeddings.json.bak", "x.txt"):
            before = self.before = self.repo.git("rev-parse", "HEAD")
            self.assertTrue(before)
            self.repo.commit(BOT, EMB, filename=name)
            code, findings = self.guard(self.repo.git("rev-parse", "HEAD"), [run_row(14, 9)])
            self.assertEqual((code, len(findings)), (1, 1), name)

    def test_the_embeddings_file_plus_another_flags(self):
        for name in (EMB_PATH, "other.txt"):
            with open(os.path.join(self.repo.path, name), "a", encoding="utf-8") as fh:
                fh.write("y\n")
            self.repo.git("add", name)
        self.repo.git("-c", f"user.name={BOT}", "-c", "user.email=x@example.invalid", "commit", "-q", "-m", EMB)
        code, _ = self.guard(self.repo.git("rev-parse", "HEAD"), [run_row(14, 9)])
        self.assertEqual(code, 1)

    def test_another_subject_or_author_flags(self):
        for author, message in ((BOT, EMB + " and more"), (BOT, "chore: re-encode all changed node embedding(s) (research t/1457)"),
                                ("Somebody", EMB)):
            self.before = self.repo.git("rev-parse", "HEAD")
            after = self.repo.commit(author, message, filename=EMB_PATH)
            code, _ = self.guard(after, [run_row(14, 9)])
            self.assertEqual(code, 1, f"{author}: {message}")

    def test_a_stray_commit_beside_the_commit_back_still_flags(self):
        self.repo.commit("Jeffrey Snover", "feat: smuggled")
        after = self.repo.commit(BOT, EMB, filename=EMB_PATH)
        code, findings = self.guard(after, [run_row(14, 9)])
        self.assertEqual(code, 1)
        self.assertIn("non-bot-regen", findings[0]["reason"])

    def test_an_unreadable_run_list_is_could_not_check_never_clean(self):
        after = self.repo.commit(BOT, EMB, filename=EMB_PATH)
        self.assertEqual(self.guard(after, [], run_list_error="HTTP 502")[0], 2)


if __name__ == "__main__":
    unittest.main()
