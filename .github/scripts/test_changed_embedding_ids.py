"""Tests for changed_embedding_ids.py (research t/1457). Run: python -m unittest .github/scripts/test_changed_embedding_ids.py"""
import json
import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(__file__))
import changed_embedding_ids as c  # noqa: E402


def g(repo, *a):
    subprocess.run(["git", "-C", repo, "-c", "user.email=t@t", "-c", "user.name=t", *a], check=True, capture_output=True)


def put(repo, rel, obj):
    p = os.path.join(repo, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f:
        f.write(obj if isinstance(obj, str) else json.dumps(obj))


def commit(repo, msg):
    g(repo, "add", "-A")
    g(repo, "commit", "-q", "-m", msg)
    return subprocess.run(["git", "-C", repo, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()


def base(repo):
    put(repo, "taxonomy/Origin/safetyist.json", {"nodes": [{"id": "saf-1", "description": "a"}, {"id": "saf-2", "description": "b"}]})
    put(repo, "taxonomy/Origin/skeptic.json", {"nodes": [{"id": "skp-1", "description": "c"}]})
    put(repo, "taxonomy/Origin/policy_actions.json", {"policies": [{"id": "pol-1", "action": "x"}]})
    put(repo, "conflicts/conflicts.json", {"conflicts": [{"claim_id": "cf-1", "description": "d"}]})
    put(repo, "taxonomy/Origin/embeddings.json", {"nodes": [{"id": "saf-1", "vector": [1]}]})  # a SKIP file: never a source
    put(repo, "taxonomy/Origin/safetyist.json.bak", {"nodes": [{"id": "saf-9"}]})
    return commit(repo, "base")


class T(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.TemporaryDirectory()
        self.repo = self.d.name
        subprocess.run(["git", "init", "-q", self.repo], check=True)
        self.b = base(self.repo)

    def tearDown(self):
        self.d.cleanup()

    def test_a_changed_description_lists_exactly_that_id(self):
        put(self.repo, "taxonomy/Origin/safetyist.json", {"nodes": [{"id": "saf-1", "description": "a2"}, {"id": "saf-2", "description": "b"}]})
        self.assertEqual(c.changed_ids(self.repo, self.b, commit(self.repo, "edit")), ["saf-1"])

    def test_no_change_lists_nothing_and_embeddings_and_bak_files_are_ignored(self):
        put(self.repo, "taxonomy/Origin/embeddings.json", {"nodes": [{"id": "saf-1", "vector": [2]}]})
        put(self.repo, "taxonomy/Origin/safetyist.json.bak", {"nodes": [{"id": "saf-9", "description": "z"}]})
        self.assertEqual(c.changed_ids(self.repo, self.b, commit(self.repo, "noise")), [])

    def test_added_and_removed_ids_are_listed_so_update_can_drop_them(self):
        put(self.repo, "taxonomy/Origin/safetyist.json", {"nodes": [{"id": "saf-2", "description": "b"}, {"id": "saf-3", "description": "new"}]})
        self.assertEqual(c.changed_ids(self.repo, self.b, commit(self.repo, "add-remove")), ["saf-1", "saf-3"])

    def test_a_new_pov_file_counts_as_all_added_and_a_deleted_one_as_all_removed(self):
        put(self.repo, "taxonomy/Origin/accelerationist.json", {"nodes": [{"id": "acc-1", "description": "e"}]})
        os.remove(os.path.join(self.repo, "taxonomy/Origin/skeptic.json"))
        self.assertEqual(c.changed_ids(self.repo, self.b, commit(self.repo, "files")), ["acc-1", "skp-1"])

    def test_policies_and_conflicts_are_sources(self):
        put(self.repo, "taxonomy/Origin/policy_actions.json", {"policies": [{"id": "pol-1", "action": "y"}]})
        put(self.repo, "conflicts/conflicts.json", {"conflicts": [{"claim_id": "cf-1", "description": "d2"}]})
        self.assertEqual(c.changed_ids(self.repo, self.b, commit(self.repo, "pc")), ["cf-1", "pol-1"])

    def test_auto_range_covers_every_edit_since_the_last_embeddings_commit_even_if_a_run_in_between_was_cancelled(self):
        # B edits saf-1, C edits saf-2 (the push event for C would only cover B..C: B's id would be lost).
        put(self.repo, "taxonomy/Origin/safetyist.json", {"nodes": [{"id": "saf-1", "description": "a-B"}, {"id": "saf-2", "description": "b"}]})
        b = commit(self.repo, "B")
        put(self.repo, "taxonomy/Origin/safetyist.json", {"nodes": [{"id": "saf-1", "description": "a-B"}, {"id": "saf-2", "description": "b-C"}]})
        cc = commit(self.repo, "C")
        self.assertEqual(c.changed_ids(self.repo, b, cc), ["saf-2"])  # the event range: loses saf-1
        out = os.path.join(self.repo, "..", "ids-auto.txt")
        self.assertEqual(c.main(["--auto-range", cc, "--repo", self.repo, "--out", out]), 0)
        with open(out, encoding="utf-8") as f:
            self.assertEqual(f.read().split(), ["saf-1", "saf-2"])
        os.remove(out)

    def test_auto_range_resets_after_a_commit_that_touches_embeddings(self):
        put(self.repo, "taxonomy/Origin/safetyist.json", {"nodes": [{"id": "saf-1", "description": "a-B"}, {"id": "saf-2", "description": "b"}]})
        put(self.repo, "taxonomy/Origin/embeddings.json", {"nodes": [{"id": "saf-1", "vector": [9]}]})  # the bot's commit-back
        commit(self.repo, "B + its embeddings")
        put(self.repo, "taxonomy/Origin/safetyist.json", {"nodes": [{"id": "saf-1", "description": "a-B"}, {"id": "saf-2", "description": "b-C"}]})
        cc = commit(self.repo, "C")
        self.assertEqual(c.last_embeddings_commit(self.repo, cc), c.git(self.repo, "rev-parse", "HEAD~1").stdout.decode().strip())
        self.assertEqual(c.changed_ids(self.repo, c.last_embeddings_commit(self.repo, cc), cc), ["saf-2"])

    def test_trailer_range_covers_an_edit_pushed_during_a_run_and_rebased_under_the_commit_back(self):
        # R patched from tip T (= self.b). Edit Y lands (T+1). R's commit-back rebased onto it (T+2) and names T.
        t = self.b
        put(self.repo, "taxonomy/Origin/safetyist.json", {"nodes": [{"id": "saf-1", "description": "a"}, {"id": "saf-2", "description": "b-Y"}]})
        commit(self.repo, "Y")
        put(self.repo, "taxonomy/Origin/embeddings.json", {"nodes": [{"id": "saf-1", "vector": [7]}]})
        g(self.repo, "add", "-A")
        g(self.repo, "commit", "-q", "-m", "chore: re-encode", "-m", "Embeddings-covers: " + t)
        tip = subprocess.run(["git", "-C", self.repo, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        self.assertEqual(c.last_embeddings_commit(self.repo, tip), t)
        self.assertEqual(c.changed_ids(self.repo, c.last_embeddings_commit(self.repo, tip), tip), ["saf-2"])  # Y is re-encoded (a superset is harmless)

    def test_without_the_trailer_the_commit_itself_is_the_base_so_Y_would_be_skipped(self):
        put(self.repo, "taxonomy/Origin/safetyist.json", {"nodes": [{"id": "saf-1", "description": "a"}, {"id": "saf-2", "description": "b-Y"}]})
        commit(self.repo, "Y")
        put(self.repo, "taxonomy/Origin/embeddings.json", {"nodes": [{"id": "saf-1", "vector": [7]}]})
        tip = commit(self.repo, "manual generate, no trailer")
        self.assertEqual(c.last_embeddings_commit(self.repo, tip), tip)
        self.assertEqual(c.changed_ids(self.repo, tip, tip), [])

    def test_FAILS_CLOSED_when_the_trailer_names_a_sha_that_is_not_a_commit(self):
        put(self.repo, "taxonomy/Origin/embeddings.json", {"nodes": []})
        g(self.repo, "add", "-A")
        g(self.repo, "commit", "-q", "-m", "x", "-m", "Embeddings-covers: " + "ab" * 20)
        tip = subprocess.run(["git", "-C", self.repo, "rev-parse", "HEAD"], capture_output=True, text=True).stdout.strip()
        with self.assertRaises(RuntimeError):
            c.last_embeddings_commit(self.repo, tip)
        self.assertEqual(c.main(["--auto-range", tip, "--repo", self.repo]), 2)

    def test_FAILS_CLOSED_when_embeddings_json_has_no_commit(self):
        d = tempfile.TemporaryDirectory()
        try:
            subprocess.run(["git", "init", "-q", d.name], check=True)
            put(d.name, "taxonomy/Origin/safetyist.json", {"nodes": []})
            tip = commit(d.name, "no embeddings")
            with self.assertRaises(RuntimeError):
                c.last_embeddings_commit(d.name, tip)
            self.assertEqual(c.main(["--auto-range", tip, "--repo", d.name]), 2)
        finally:
            d.cleanup()

    def test_FAILS_CLOSED_on_an_unparseable_source(self):
        put(self.repo, "taxonomy/Origin/safetyist.json", "{ not json")
        after = commit(self.repo, "broken")
        with self.assertRaises(RuntimeError):
            c.changed_ids(self.repo, self.b, after)
        self.assertEqual(c.main([self.b, after, "--repo", self.repo]), 2)

    def test_FAILS_CLOSED_on_an_unknown_revision(self):
        with self.assertRaises(RuntimeError):
            c.changed_ids(self.repo, "0" * 40, self.b)


if __name__ == "__main__":
    unittest.main()
