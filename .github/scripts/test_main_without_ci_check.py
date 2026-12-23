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
import re
import shutil
import subprocess
import sys
import tempfile
import unittest
from contextlib import redirect_stderr, redirect_stdout
from datetime import datetime, timedelta, timezone
from pathlib import Path
from unittest import mock

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import main_without_ci_check as m  # noqa: E402

BOT = m.BOT_AUTHOR_NAME
REGEN_MSG = "chore: regenerate source_index.json (t/3788)"
SRC_PATH = "taxonomy/Origin/source_index.json"
SRC_WORKFLOW = ".github/workflows/source-index-regen.yml"


class Repo:
    def __init__(self):
        self.path = tempfile.mkdtemp(prefix="t4227-")
        self.git("init", "-q", "-b", "main")
        self.git("config", "commit.gpgsign", "false")
        self.commit("seed", "seed", filename=SRC_PATH)

    def regen(self):
        return self.commit(BOT, REGEN_MSG, filename=SRC_PATH)

    def git(self, *args):
        r = subprocess.run(["git", "-C", self.path, *args], capture_output=True, text=True)
        if r.returncode != 0:
            raise RuntimeError(f"git {args}: {r.stderr}")
        return r.stdout.strip()

    def commit(self, author_name, message, filename="f.txt", content="x"):
        full = os.path.join(self.path, filename)
        os.makedirs(os.path.dirname(full), exist_ok=True)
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
        before = self.repo.regen()
        self.repo.commit("Jeffrey Snover", "feat(ci): single shared REGEN_INPUTS source")
        self.repo.commit(BOT, "ci-probe(t/4064): stray probe commit")
        after = self.repo.regen()
        update = {"before": before, "after": after, "actor": BOT, "activity_type": "push"}
        commits = m.commits_in_range(before, after, cwd=self.repo.path)
        self.assertEqual(len(commits), 3)  # sanity: the fixture built what it meant to
        reason = m.classify_update(update, commits, has_ci_run=False, acked_shas=set())
        self.assertIsNotNone(reason)
        self.assertIn("non-bot-regen", reason)

    def test_2_bot_update_only_regen_commits_silent(self):
        """Fixture 2: a bot ref-update with only bot regen commits -- the ordinary,
        expected case -- stays silent."""
        before = self.repo.regen()
        after = self.repo.regen()
        update = {"before": before, "after": after, "actor": BOT, "activity_type": "push"}
        commits = m.commits_in_range(before, after, cwd=self.repo.path)
        self.assertEqual(len(commits), 1)
        reason = m.classify_update(update, commits, has_ci_run=False, acked_shas=set(), attested_shas={after})
        self.assertIsNone(reason)

    def test_3_human_push_multi_commit_one_run_at_tip_silent(self):
        """Fixture 3 (Problem 1 from the TL review): a normal 3-commit human push that
        got one run at the tip must NOT be flagged -- this is what a per-commit
        headSha check got wrong in the first design."""
        before = self.repo.regen()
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
        before = self.repo.regen()
        after = self.repo.commit("Jeffrey Snover", "feat: direct push, no CI run")
        update = {"before": before, "after": after, "actor": "Jeffrey Snover", "activity_type": "push"}
        reason = m.classify_update(update, commits=[], has_ci_run=False, acked_shas=set())
        self.assertIsNotNone(reason)
        self.assertIn("no push-event CI run", reason)

    def test_5_force_push_always_flags(self):
        """Fixture 5: activity_type force_push always flags, regardless of actor or
        whether a run exists for `after` -- it rewrites the history this script reasons
        about."""
        before = self.repo.regen()
        after = self.repo.regen()  # even an all-bot-regen range
        update = {"before": before, "after": after, "actor": BOT, "activity_type": "force_push"}
        reason = m.classify_update(update, commits=[], has_ci_run=True, acked_shas=set())
        self.assertIsNotNone(reason)
        self.assertIn("force-push", reason)

    def test_6_flagged_update_in_ack_file_silent(self):
        """Fixture 6: an update that would otherwise flag is silenced once its `after`
        SHA is in the ack file."""
        before = self.repo.regen()
        after = self.repo.commit("Jeffrey Snover", "feat: direct push, acked after the fact")
        update = {"before": before, "after": after, "actor": "Jeffrey Snover", "activity_type": "push"}
        reason_unacked = m.classify_update(update, commits=[], has_ci_run=False, acked_shas=set())
        self.assertIsNotNone(reason_unacked)
        reason_acked = m.classify_update(update, commits=[], has_ci_run=False, acked_shas={after})
        self.assertIsNone(reason_acked)


EMB = "chore: re-encode 4 changed node embedding(s) (research t/1457)"
EMB_PATH = "taxonomy/Origin/embeddings.json"


GITHUB_DIR = Path(__file__).resolve().parents[1]
WORKFLOW = ".github/workflows/embeddings-regen.yml"


def now():
    return (datetime.now(timezone.utc) - timedelta(minutes=10)).strftime("%Y-%m-%dT%H:%M:%SZ")


def run(path=WORKFLOW, branch="main", event="push", head_sha=None):
    return {"path": path, "head_branch": branch, "event": event, "head_sha": head_sha}


class TestEmbeddingsCommitBack(unittest.TestCase):
    """t/3041: the whole guard (main()) on real git history; only the GitHub replies are stood in."""

    def setUp(self):
        self.repo = Repo()
        os.makedirs(os.path.join(self.repo.path, "taxonomy", "Origin"), exist_ok=True)
        self.repo.commit("seed", "seed", filename=EMB_PATH)
        self.before = self.repo.regen()

    def tearDown(self):
        self.repo.cleanup()

    def bot_commit(self, message=EMB, author=BOT):
        self.repo.git("-c", f"user.name={author}", "-c", "user.email=x@example.invalid", "commit", "-q", "-m", message)
        return self.repo.git("rev-parse", "HEAD")

    def guard(self, after, attested=None, runs=None, error=None, total=None):
        """attested: {sha: run id}; runs: {run id: run}."""
        attested = {after: 7} if attested is None else attested
        runs = {7: run()} if runs is None else runs

        def gh(args):
            joined = " ".join(args)
            if "/activity" in joined:
                if "page=1" not in args:
                    return "[]"
                return json.dumps([{"before": self.before, "after": after, "actor": {"login": BOT},
                                    "activity_type": "push", "timestamp": now()}])
            if "/actions/" in joined and error:
                raise RuntimeError(error)
            if "/actions/artifacts" in joined:
                name = next(a for a in args if a.startswith("name="))[5:]
                found = [{"name": name, "workflow_run": {"id": rid}} for sha, rid in attested.items()
                         if name == "embeddings-pushed-" + sha]
                return json.dumps({"total_count": len(found) if total is None else total, "artifacts": found})
            if "/actions/runs/" in joined:
                reply = runs[int(args[-1].rsplit("/", 1)[1])]
                return json.dumps(dict(reply, head_sha=reply["head_sha"] or self.before))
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

    def commit_back(self):
        return self.repo.commit(BOT, EMB, filename=EMB_PATH)

    def test_the_commit_back_its_own_run_recorded_is_silent(self):
        after = self.commit_back()
        self.assertEqual(self.guard(after), (0, []))
        self.assertEqual(self.guard(after, runs={7: run(event="workflow_dispatch")}), (0, []))

    def test_the_content_alone_is_not_enough(self):
        after = self.commit_back()
        cases = {
            "no artifact (a regeneration merely running proves nothing)": {"attested": {}},
            "the artifact names another commit": {"attested": {"0" * 40: 7}},
            "another workflow's artifact": {"runs": {7: run(path=".github/workflows/x.yml")}},
            "a run on a branch": {"runs": {7: run(branch="probe")}},
            "a pull request run": {"runs": {7: run(event="pull_request")}},
        }
        for name, case in cases.items():
            code, findings = self.guard(after, **case)
            self.assertEqual((code, len(findings)), (1, 1), name)

    def test_a_run_whose_head_is_not_on_main_before_the_push_flags(self):
        # a tag named "main" reports head_branch main too: its commit is off main
        self.repo.git("checkout", "-q", "-b", "side")
        side = self.repo.commit(BOT, "tagged elsewhere", filename="side.txt")
        self.repo.git("checkout", "-q", "main")
        after = self.commit_back()
        for name, head in (("a commit off main", side), ("the pushed commit itself", after), ("an unknown commit", "1" * 40)):
            code, findings = self.guard(after, runs={7: run(head_sha=head)})
            self.assertEqual((code, len(findings)), (1, 1), name)
        older = self.repo.git("rev-parse", self.before + "~1")
        self.assertEqual(self.guard(after, runs={7: run(head_sha=older)}), (0, []))

    def assert_flags(self, after):
        code, findings = self.guard(after)
        self.assertEqual((code, len(findings)), (1, 1))

    def test_a_deleted_embeddings_file_flags(self):
        self.repo.git("rm", "-q", EMB_PATH)
        self.assert_flags(self.bot_commit())

    def test_an_added_embeddings_file_flags(self):
        self.repo.git("rm", "-q", EMB_PATH)
        self.before = self.bot_commit("seed: drop or add")
        self.assert_flags(self.commit_back())

    def test_a_type_change_flags(self):
        blob = self.repo.git("rev-parse", "HEAD:" + EMB_PATH)
        self.repo.git("update-index", "--cacheinfo", f"120000,{blob},{EMB_PATH}")
        self.assert_flags(self.bot_commit())

    def test_a_mode_change_flags(self):
        self.repo.git("update-index", "--chmod=+x", EMB_PATH)
        self.assert_flags(self.bot_commit())

    def test_any_other_file_flags(self):
        for name in ("taxonomy/Origin/accelerationist.json", "taxonomy/Origin/embeddings.json.bak"):
            self.before = self.repo.git("rev-parse", "HEAD")
            self.assert_flags(self.repo.commit(BOT, EMB, filename=name))

    def test_the_embeddings_file_plus_another_flags(self):
        for name in (EMB_PATH, "other.txt"):
            with open(os.path.join(self.repo.path, name), "a", encoding="utf-8") as fh:
                fh.write("y\n")
            self.repo.git("add", name)
        self.assert_flags(self.bot_commit())

    def test_another_subject_or_author_flags(self):
        for author, message in ((BOT, EMB + " and more"), (BOT, "chore: re-encode all changed node embedding(s) (research t/1457)"),
                                ("Somebody", EMB)):
            self.before = self.repo.git("rev-parse", "HEAD")
            self.assert_flags(self.repo.commit(author, message, filename=EMB_PATH))

    def test_only_the_pushed_commit_is_excused_not_one_beneath_it(self):
        self.commit_back()
        self.assert_flags(self.commit_back())

    def test_a_range_of_two_commits_flags_even_over_another_regeneration(self):
        self.repo.regen()
        self.assert_flags(self.commit_back())

    def test_a_stray_commit_beneath_the_commit_back_still_flags(self):
        self.repo.commit("Jeffrey Snover", "feat: smuggled")
        code, findings = self.guard(self.commit_back())
        self.assertEqual(code, 1)
        self.assertIn("non-bot-regen", findings[0]["reason"])

    def test_an_unreadable_or_truncated_reply_is_could_not_check_never_clean(self):
        after = self.commit_back()
        self.assertEqual(self.guard(after, error="HTTP 502")[0], 2)
        self.assertEqual(self.guard(after, total=101)[0], 2)


class TestSourceIndexCommitBack(unittest.TestCase):
    """t/3042: the whole guard (main()) on real git history; only the GitHub replies are stood in."""

    def setUp(self):
        self.repo = Repo()
        self.before = self.repo.git("rev-parse", "HEAD")

    def tearDown(self):
        self.repo.cleanup()

    def bot_commit(self, message=REGEN_MSG):
        self.repo.git("-c", f"user.name={BOT}", "-c", "user.email=x@example.invalid", "commit", "-q", "-m", message)
        return self.repo.git("rev-parse", "HEAD")

    def guard(self, after, attested=None, run_reply=None, error=None, total=None, acked=()):
        attested = {after: 7} if attested is None else attested
        run_reply = run(path=SRC_WORKFLOW) if run_reply is None else run_reply

        def gh(args):
            joined = " ".join(args)
            if "/activity" in joined:
                if "page=1" not in args:
                    return "[]"
                return json.dumps([{"before": self.before, "after": after, "actor": {"login": BOT},
                                    "activity_type": "push", "timestamp": now()}])
            if "/actions/" in joined and error:
                raise RuntimeError(error)
            if "/actions/artifacts" in joined:
                name = next(a for a in args if a.startswith("name="))[5:]
                found = [{"name": name, "workflow_run": {"id": rid}} for sha, rid in attested.items()
                         if name == "source-index-pushed-" + sha]
                return json.dumps({"total_count": len(found) if total is None else total, "artifacts": found})
            if "/actions/runs/" in joined:
                return json.dumps(dict(run_reply, head_sha=run_reply["head_sha"] or self.before))
            return "[]"

        out = os.path.join(self.repo.path, "findings.json")
        argv = ["x", "--repo", "o/r", "--git-cwd", self.repo.path, "--findings-out", out]
        ack = os.path.join(self.repo.path, "ack.txt")
        with open(ack, "w", encoding="utf-8") as fh:
            fh.write("".join(sha + " reviewed\n" for sha in acked))
        argv += ["--ack-file", ack]
        with mock.patch.object(m, "run_gh", gh), mock.patch.object(sys, "argv", argv), \
                redirect_stdout(io.StringIO()), redirect_stderr(io.StringIO()):
            code = m.main()
        if code == 2:
            return code, []
        with open(out, encoding="utf-8") as fh:
            return code, json.load(fh)

    def assert_flags(self, after, **kw):
        code, findings = self.guard(after, **kw)
        self.assertEqual(code, 1)
        self.assertIn("non-bot-regen", findings[0]["reason"])

    def test_the_recorded_commit_back_is_silent(self):
        self.assertEqual(self.guard(self.repo.regen()), (0, []))

    def test_without_an_artifact_or_with_another_run_it_flags(self):
        after = self.repo.regen()
        self.assert_flags(after, attested={})
        for reply in (run(), run(path=SRC_WORKFLOW, branch="x"), run(path=SRC_WORKFLOW, event="pull_request"),
                      run(path=SRC_WORKFLOW, head_sha=after)):
            self.assert_flags(after, run_reply=reply)

    def test_a_spoofed_subject_flags(self):
        for message in (REGEN_MSG + " and more", "chore: regenerate source_index.json", "chore: regenerate source_index.json (t/1)"):
            self.before = self.repo.git("rev-parse", "HEAD")
            self.assert_flags(self.repo.commit(BOT, message, filename=SRC_PATH))

    def test_an_extra_or_other_path_flags(self):
        self.assert_flags(self.repo.commit(BOT, REGEN_MSG, filename="scripts/x.py"))
        for name in (SRC_PATH, "other.txt"):
            with open(os.path.join(self.repo.path, name), "a", encoding="utf-8") as fh:
                fh.write("y\n")
            self.repo.git("add", name)
        self.before = self.repo.git("rev-parse", "HEAD")
        self.assert_flags(self.bot_commit())

    def test_a_deletion_flags(self):
        self.repo.git("rm", "-q", SRC_PATH)
        self.assert_flags(self.bot_commit())

    def test_a_type_or_mode_change_flags(self):
        self.repo.git("update-index", "--chmod=+x", SRC_PATH)
        self.assert_flags(self.bot_commit())
        self.before = self.repo.git("rev-parse", "HEAD")
        blob = self.repo.git("rev-parse", "HEAD:" + SRC_PATH)
        self.repo.git("update-index", "--cacheinfo", f"120000,{blob},{SRC_PATH}")
        self.assert_flags(self.bot_commit())

    def test_two_commit_backs_in_one_update_flag(self):
        self.repo.regen()
        self.assert_flags(self.repo.regen())

    def test_an_unreadable_or_truncated_reply_is_could_not_check_never_clean(self):
        after = self.repo.regen()
        self.assertEqual(self.guard(after, error="HTTP 502")[0], 2)
        self.assertEqual(self.guard(after, total=101)[0], 2)

    def test_history_without_an_artifact_flags_whether_one_commit_or_several(self):
        """A lookalike made by hand has the same author, subject and file as a real regen."""
        self.assert_flags(self.repo.regen(), attested={})
        self.before = self.repo.git("rev-parse", "HEAD")
        self.repo.regen()
        self.assert_flags(self.repo.regen(), attested={})

    def test_an_acknowledged_sha_is_silent_and_excuses_only_that_update(self):
        old = self.repo.regen()
        self.assertEqual(self.guard(old, attested={}, acked=[old]), (0, []))
        self.before = old
        self.assert_flags(self.repo.regen(), attested={}, acked=[old])


class TestTheRegenWorkflowStepConditions(unittest.TestCase):
    """t/3042: which steps of source-index-regen.yml run when one of them fails, by GitHub's `if:` rules."""

    def run_job(self, fails=()):
        text = (GITHUB_DIR / "workflows" / "source-index-regen.yml").read_text(encoding="utf-8").replace("\r\n", "\n")
        steps = re.split(r"(?m)^      - name: ", text.split("\n    steps:\n", 1)[1])[1:]
        failed, outcome, ran = False, {}, []
        outputs = {"steps.inputcheck.outputs.inputs_changed": "true"}
        for step in steps:
            name = step.split("\n", 1)[0]
            key = lambda k: (re.search(r"(?m)^        " + k + r": (.+)$", step) or [None, None])[1]
            expr = key("if") or "success()"
            if not re.search(r"(success|failure|always|cancelled)\(\)", expr):
                expr = "success() && (" + expr + ")"
            expr = expr.replace("success()", str(not failed)).replace("failure()", str(failed)).replace("always()", "True")
            expr = re.sub(r"steps\.(\w+)\.outcome", lambda g: repr(outcome.get(g[1], "")), expr)
            expr = re.sub(r"steps\.\w+\.outputs\.\w+", lambda g: repr(outputs.get(g[0], "")), expr)
            result = "skipped"
            if eval(expr.replace("&&", " and ").replace("||", " or ")):
                result = "failure" if any(name.startswith(f) for f in fails) else "success"
                ran.append(name.split(" (")[0])
            if key("id"):
                outcome[key("id")] = result
                if key("id") == "commit" and result == "success":
                    outputs["steps.commit.outputs.pushed_sha"] = "a" * 40
            failed = failed or (result == "failure" and key("continue-on-error") != "true")
        return ran

    LEGC, RECORD = "Post-regen leg-c", "Record the pushed commit"
    LEGC_ALERT, REGEN_ALERT = "Alert — idempotent issue on post-regen leg-c red / not evaluated", "Alert — idempotent issue on regen failure"

    def test_a_clean_run_records_and_alerts_nothing(self):
        ran = self.run_job()
        self.assertIn(self.RECORD, ran)
        self.assertFalse([n for n in ran if n.startswith("Alert")])

    def test_a_failed_upload_after_a_push_keeps_the_leg_c_check_and_alerts(self):
        ran = self.run_job(fails=[self.RECORD])
        self.assertIn(self.LEGC, ran)
        self.assertIn(self.REGEN_ALERT, ran)
        ran = self.run_job(fails=[self.RECORD, self.LEGC])
        self.assertIn(self.LEGC_ALERT, ran)
        self.assertIn(self.REGEN_ALERT, ran)

    def test_a_failed_leg_c_or_its_alert_does_not_skip_the_upload(self):
        self.assertIn(self.RECORD, self.run_job(fails=[self.LEGC]))
        ran = self.run_job(fails=[self.LEGC, "Alert — idempotent issue on post-regen"])
        self.assertIn(self.RECORD, ran)
        self.assertNotIn(self.REGEN_ALERT, ran)
        self.assertIn(self.REGEN_ALERT, self.run_job(fails=[self.LEGC, "Alert — idempotent issue on post-regen", self.RECORD]))

    def test_a_failed_push_records_nothing(self):
        ran = self.run_job(fails=["Commit regenerated index"])
        self.assertNotIn(self.RECORD, ran)
        self.assertIn(self.REGEN_ALERT, ran)


class TestTheRegenFailureAlertText(unittest.TestCase):
    """t/3042: the alert step's own script, run by bash; only `gh` and the `${{ }}` values are stood in."""

    SHA = "b" * 40

    def body(self, pushed="", commit="success", record="success", legc="success", verdict="green"):
        text = (GITHUB_DIR / "workflows" / "source-index-regen.yml").read_text(encoding="utf-8").replace("\r\n", "\n")
        step = text.split("- name: Alert \u2014 idempotent issue on regen failure\n", 1)[1]
        script = "\n".join(line[10:] for line in step.split("        run: |\n", 1)[1].split("\n"))
        script = re.sub(r"\$\{\{.*?\}\}", "main", script)
        base = Path(tempfile.mkdtemp(prefix="t3042-al-"))
        self.addCleanup(shutil.rmtree, base, ignore_errors=True)
        fake = 'gh() { if [ "$1 $2" = "issue create" ]; then shift 2; while [ $# -gt 0 ]; do case "$1" in --title) printf %s "$2" > title;; --body) printf %s "$2" > body;; esac; shift 2; done; fi; }\n'
        env = dict(os.environ, PUSHED_SHA=pushed, COMMIT_OUTCOME=commit, RECORD_OUTCOME=record, LEGC_OUTCOME=legc, LEGC_VERDICT=verdict)
        done = subprocess.run([bash(), "-c", "set -eo pipefail\n" + fake + script], cwd=base, env=env, capture_output=True, text=True, encoding="utf-8")
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        return (base / "title").read_text(encoding="utf-8"), (base / "body").read_text(encoding="utf-8")

    def assert_pushed_and_unrecorded(self, title, body, legc):
        self.assertIn("was pushed but", title)
        self.assertIn("pushed as " + self.SHA, body)
        self.assertIn("no provenance artifact", body)
        self.assertIn("does not establish whether the index is current", body)
        self.assertIn("(staleness): " + legc + ".", body)
        for wrong in ("stale with", "commit-back failed", "not stale", "regeneration failed"):
            self.assertNotIn(wrong, title + body)

    def test_an_upload_failure_after_a_push(self):
        self.assert_pushed_and_unrecorded(*self.body(pushed=self.SHA, record="failure"), "green")

    def test_an_upload_failure_with_leg_c_red_or_unknown(self):
        self.assert_pushed_and_unrecorded(*self.body(pushed=self.SHA, record="failure", legc="failure", verdict="red"), "red")
        self.assert_pushed_and_unrecorded(*self.body(pushed=self.SHA, record="failure", legc="failure", verdict=""), "no verdict")
        self.assert_pushed_and_unrecorded(*self.body(pushed=self.SHA, record="failure", legc="skipped", verdict=""), "did not run")

    def test_a_failure_before_the_push_keeps_the_stale_wording(self):
        title, body = self.body(commit="failure", record="skipped", legc="skipped", verdict="")
        self.assertIn("regeneration failed", title)
        self.assertIn("commit-back failed", body)
        self.assertIn("now stale", body)
        self.assertNotIn("pushed as", body)

    def test_nothing_to_push_claims_neither(self):
        title, body = self.body(record="skipped")
        self.assertIn("nothing to push", title)
        self.assertNotIn("stale with", body)
        self.assertNotIn("pushed as", body)


def bash():
    git_bash = r"C:\Program Files\Git\bin\bash.exe"
    return git_bash if os.path.exists(git_bash) else shutil.which("bash")


class TestTheCommitStepRecordsWhatItPushed(unittest.TestCase):
    """The workflow's own commit step, run by bash against a local bare remote."""

    def test_the_recorded_sha_is_the_commit_on_the_remote_even_after_a_rebase(self):
        text = (GITHUB_DIR / "workflows" / "embeddings-regen.yml").read_text(encoding="utf-8").replace("\r\n", "\n")
        block = text.split("- name: Commit the patched embeddings\n", 1)[1].split("        run: |\n", 1)[1]
        script = "\n".join(line[10:] for line in block.split("\n      # ", 1)[0].split("\n"))
        base = Path(tempfile.mkdtemp(prefix="t3041-"))
        self.addCleanup(shutil.rmtree, base, ignore_errors=True)

        def git(cwd, *args):
            done = subprocess.run(["git", "-C", str(cwd), "-c", "user.name=t", "-c", "user.email=t@example.invalid",
                                   "-c", "core.autocrlf=false", *args], capture_output=True, text=True, check=True)
            return done.stdout.strip()

        origin, work, other = base / "origin.git", base / "work", base / "other"
        subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(origin)], check=True)
        subprocess.run(["git", "clone", "-q", str(origin), str(work)], check=True, capture_output=True)
        (work / ".github" / "scripts").mkdir(parents=True)
        shutil.copy(GITHUB_DIR / "scripts" / "regen-push-target.sh", work / ".github" / "scripts")
        (work / "taxonomy" / "Origin").mkdir(parents=True)
        (work / EMB_PATH).write_text("{}\n", encoding="utf-8")
        git(work, "add", "-A")
        git(work, "commit", "-q", "-m", "base")
        git(work, "push", "-q", "origin", "HEAD:main")
        subprocess.run(["git", "clone", "-q", str(origin), str(other)], check=True, capture_output=True)
        (other / "n.txt").write_text("x\n", encoding="utf-8")   # main moves mid-run: the first push is rejected
        git(other, "add", "-A")
        git(other, "commit", "-q", "-m", "moved")
        git(other, "push", "-q", "origin", "HEAD:main")
        (work / EMB_PATH).write_text('{"a": 1}\n', encoding="utf-8")
        (base / "ids.txt").write_text("a\n", encoding="utf-8")
        # the step points origin at github.com; rewrite that address to the local bare repo
        git(work, "config", f"url.{origin.as_posix()}.insteadOf", "https://x-access-token:t@github.com/AI-Rosetta-Stone/ai-triad-data.git")
        env = dict(os.environ, GH_TOKEN="t", GITHUB_REF="refs/heads/main", PATCH_BASE=git(work, "rev-parse", "HEAD"),
                   RUNNER_TEMP=base.as_posix(), GITHUB_OUTPUT=(base / "out.txt").as_posix())
        done = subprocess.run([bash(), "-c", script], cwd=work, env=env, capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        pushed = git(origin, "rev-parse", "main")
        self.assertEqual((base / "out.txt").read_text().strip(), "pushed_sha=" + pushed)
        self.assertEqual((base / "pushed-sha.txt").read_text().strip(), pushed)
        self.assertIn("name: " + m.PUSHED_ARTIFACT_PREFIX + "${{ steps.commit.outputs.pushed_sha }}", text)


    def test_the_source_index_step_records_the_same_way(self):
        text = (GITHUB_DIR / "workflows" / "source-index-regen.yml").read_text(encoding="utf-8").replace("\r\n", "\n")
        block = text.split("- name: Commit regenerated index\n", 1)[1].split("        run: |\n", 1)[1]
        script = "set -eo pipefail\n" + "\n".join(line[10:] for line in block.split("\n      - name: ", 1)[0].split("\n      # ", 1)[0].split("\n"))
        base = Path(tempfile.mkdtemp(prefix="t3042-"))
        self.addCleanup(shutil.rmtree, base, ignore_errors=True)

        def git(cwd, *args):
            done = subprocess.run(["git", "-C", str(cwd), "-c", "user.name=t", "-c", "user.email=t@example.invalid",
                                   "-c", "core.autocrlf=false", *args], capture_output=True, text=True, check=True)
            return done.stdout.strip()

        origin, work = base / "origin.git", base / "work"
        subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(origin)], check=True)
        subprocess.run(["git", "clone", "-q", str(origin), str(work)], check=True, capture_output=True)
        (work / ".github" / "scripts").mkdir(parents=True)
        shutil.copy(GITHUB_DIR / "scripts" / "regen-push-target.sh", work / ".github" / "scripts")
        (work / "taxonomy" / "Origin").mkdir(parents=True)
        (work / SRC_PATH).write_text("{}\n", encoding="utf-8")
        git(work, "add", "-A")
        git(work, "commit", "-q", "-m", "base")
        git(work, "push", "-q", "origin", "HEAD:main")
        (work / SRC_PATH).write_text('{"a": 1}\n', encoding="utf-8")
        git(work, "config", f"url.{origin.as_posix()}.insteadOf", "https://x-access-token:t@github.com/AI-Rosetta-Stone/ai-triad-data.git")
        env = dict(os.environ, GH_TOKEN="t", GITHUB_REF="refs/heads/main",
                   RUNNER_TEMP=base.as_posix(), GITHUB_OUTPUT=(base / "out.txt").as_posix())
        done = subprocess.run([bash(), "-c", script], cwd=work, env=env, capture_output=True, text=True)
        self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
        pushed = git(origin, "rev-parse", "main")
        self.assertEqual((base / "out.txt").read_text().strip(), "pushed_sha=" + pushed)
        self.assertEqual((base / "pushed-sha.txt").read_text().strip(), pushed)
        self.assertIn("name: " + m.SOURCE_INDEX_ARTIFACT_PREFIX + "${{ steps.commit.outputs.pushed_sha }}", text)


SHIM = '''import json, os, sys
sys.path.insert(0, os.environ["SCRIPTS"])
import main_without_ci_check as m
with open(os.environ["FIXTURE"], encoding="utf-8") as fh:
    fixture = json.load(fh)
def gh(args):
    joined = " ".join(args)
    if "/activity" in joined:
        return json.dumps(fixture["activity"]) if "page=1" in args else "[]"
    if "/actions/artifacts" in joined:
        return json.dumps(fixture["artifacts"])
    if "/actions/runs/" in joined:
        return json.dumps(fixture["run"])
    return "[]"
m.run_gh = gh
sys.argv = ["x"] + sys.argv[2:]
sys.exit(m.main())
'''

FAKE_GH = '''#!/usr/bin/env bash
echo "$*" >> "$GH_LOG"
if [ "$1 $2" = "issue list" ]; then
  case "$*" in *"could NOT run"*) echo '[]' ;; *) cat "$ISSUES" ;; esac
fi
'''


@unittest.skipUnless(bash() and shutil.which("jq"), "needs bash and jq")
class TestTheWatchdogStepLifecycle(unittest.TestCase):
    """data-compliance-watchdog.yml's own step: flagged while the artifact is missing, closed once it is there."""

    def test_an_issue_opened_before_the_artifact_appeared_is_closed_with_that_reason(self):
        text = (GITHUB_DIR / "workflows" / "data-compliance-watchdog.yml").read_text(encoding="utf-8").replace("\r\n", "\n")
        step = text.split("- name: Flag main ref-updates that never ran CI (t/4227)\n", 1)[1].split("        run: |\n", 1)[1]
        lines = []
        for line in step.split("\n"):
            if line and not line.startswith(" " * 10):
                break
            lines.append(line[10:])
        base = Path(tempfile.mkdtemp(prefix="t3041-wd-"))
        self.addCleanup(shutil.rmtree, base, ignore_errors=True)
        script = re.sub(r"\$\{\{.*?\}\}", "x", "\n".join(lines)).replace("/tmp/", base.as_posix() + "/")
        repo = Repo()
        self.addCleanup(repo.cleanup)
        os.makedirs(os.path.join(repo.path, "taxonomy", "Origin"), exist_ok=True)
        repo.commit("seed", "seed", filename=EMB_PATH)
        before = repo.git("rev-parse", "HEAD")
        after = repo.commit(BOT, EMB, filename=EMB_PATH)
        (base / "bin").mkdir()
        (base / "shim.py").write_text(SHIM, encoding="utf-8", newline="\n")
        (base / "bin" / "gh").write_text(FAKE_GH, encoding="utf-8", newline="\n")
        (base / "bin" / "python3").write_text(
            f'#!/usr/bin/env bash\nexec "{Path(sys.executable).as_posix()}" "{(base / "shim.py").as_posix()}" "$@"\n',
            encoding="utf-8", newline="\n")
        for name in ("gh", "python3"):
            os.chmod(base / "bin" / name, 0o755)
        title = "data main advanced without CI"
        activity = [{"before": before, "after": after, "actor": {"login": BOT}, "activity_type": "push", "timestamp": now()}]

        def tick(artifacts, issues):
            (base / "fixture.json").write_text(json.dumps({
                "activity": activity, "run": run(head_sha=before),
                "artifacts": {"total_count": len(artifacts), "artifacts": artifacts}}), encoding="utf-8")
            (base / "issues.json").write_text(json.dumps(issues), encoding="utf-8")
            (base / "gh.log").write_text("", encoding="utf-8")
            env = dict(os.environ, SCRIPTS=str(GITHUB_DIR / "scripts"), FIXTURE=str(base / "fixture.json"),
                       ISSUES=(base / "issues.json").as_posix(), GH_LOG=(base / "gh.log").as_posix(),
                       FAKEBIN=(base / "bin").as_posix(), REPO="o/r", GH_TOKEN="not-a-token",
                       MAIN_WITHOUT_CI_TITLE=title, ESCALATE_TO="someone")
            prefix = 'PATH="$(cygpath -u "$FAKEBIN" 2>/dev/null || echo "$FAKEBIN"):$PATH"\n'
            done = subprocess.run([bash(), "-c", prefix + script], cwd=repo.path, env=env, capture_output=True, text=True)
            self.assertEqual(done.returncode, 0, done.stdout + done.stderr)
            return (base / "gh.log").read_text(encoding="utf-8")

        first = tick([], [])
        self.assertIn("issue create", first)
        self.assertNotIn("issue close", first)
        artifact = {"name": "embeddings-pushed-" + after, "workflow_run": {"id": 7}}
        second = tick([artifact], [{"number": 9, "title": title}])
        self.assertIn("issue close 9", second)
        self.assertIn("are currently flagged; prior findings may have been acknowledged, acquired supporting evidence, or aged out", second)
        self.assertNotIn("issue create", second)


if __name__ == "__main__":
    unittest.main()
