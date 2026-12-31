"""Arms for the rationale guard in .githooks/pre-commit (t/2945, t/3950).

Each arm is a real `git commit` in a throwaway repo, bare and by pathspec, so the
deployed hook runs against the same index as in production.
"""
import json
import os
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

HOOKS = Path(os.environ.get("HOOK_SRC") or Path(__file__).resolve().parents[1])
EDGES = "taxonomy/Origin/edges.json"


def edge(source, target, rationale="because", **other):
    return {"source": source, "type": "SUPPORTS", "target": target, "rationale": rationale,
            "confidence": 0.9, "discovered_at": "2026-12-29T00:00:00Z", **other}


class RationaleGuard(unittest.TestCase):
    def commit(self, before, after, pathspec):
        root = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, root, ignore_errors=True)
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}

        def git(*args, check=True):
            return subprocess.run(["git", "-C", str(root), *args], capture_output=True, text=True,
                                  env=env, check=check)

        def write(edges):
            (root / EDGES).write_text(json.dumps({"edges": edges}, indent=2), encoding="utf-8")

        git("init", "-q")
        git("config", "user.name", "arm")
        git("config", "user.email", "arm@example.invalid")
        (root / EDGES).parent.mkdir(parents=True)
        write(before)
        git("add", EDGES)
        git("commit", "-q", "--no-verify", "-m", "before")
        git("config", "core.hooksPath", HOOKS.as_posix())
        write(after)
        if pathspec:
            return git("commit", "-m", "after", "--", EDGES, check=False)
        git("add", EDGES)
        return git("commit", "-m", "after", check=False)

    def assert_accepted(self, before, after):
        for pathspec in (False, True):
            with self.subTest(pathspec=pathspec):
                r = self.commit(before, after, pathspec)
                self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def assert_refused(self, before, after, count):
        for pathspec in (False, True):
            with self.subTest(pathspec=pathspec):
                r = self.commit(before, after, pathspec)
                self.assertNotEqual(r.returncode, 0, r.stdout + r.stderr)
                self.assertIn(f"{count} edge(s) would lose rationale", r.stderr)

    def test_moved_target_passes(self):
        self.assert_accepted([edge("a", "b")], [edge("a", "c")])

    def test_moved_source_passes(self):
        self.assert_accepted([edge("a", "b")], [edge("c", "b")])

    def test_two_moves_pass(self):
        self.assert_accepted([edge("a", "b"), edge("d", "b")], [edge("a", "c"), edge("d", "c")])

    def test_move_with_changed_rationale_is_refused(self):
        self.assert_refused([edge("a", "b")], [edge("a", "c", "because ")], 1)

    def test_move_with_another_field_changed_is_refused(self):
        self.assert_refused([edge("a", "b")], [edge("a", "c", confidence=0.5)], 1)

    def test_change_of_type_is_refused(self):
        self.assert_refused([edge("a", "b")], [dict(edge("a", "c"), type="WEAKENS")], 1)

    def test_both_endpoints_changed_is_refused(self):
        self.assert_refused([edge("a", "b")], [edge("c", "d")], 1)

    def test_plain_removal_is_refused(self):
        self.assert_refused([edge("a", "b"), edge("x", "y", "other")], [edge("x", "y", "other")], 1)

    def test_one_addition_answers_for_one_removal(self):
        self.assert_refused([edge("a", "b"), edge("d", "b")], [edge("a", "b", ""), edge("a", "c")], 2)
        self.assert_refused([edge("a", "b"), edge("a", "d")], [edge("a", "c")], 1)

    def test_existing_edge_does_not_answer_for_a_removal(self):
        self.assert_refused([edge("a", "b"), edge("a", "c")], [edge("a", "c")], 1)

    def test_emptied_rationale_is_refused(self):
        self.assert_refused([edge("a", "b")], [edge("a", "b", "")], 1)


if __name__ == "__main__":
    unittest.main()
