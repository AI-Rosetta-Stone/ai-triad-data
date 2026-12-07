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
