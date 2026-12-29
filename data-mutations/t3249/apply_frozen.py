"""Apply the frozen actions of t/3249 to policy_actions.json and nothing else.

    python apply_frozen.py actions_t3249.json <base policy_actions.json> <out.json>

Each of the file's existing references must match the frozen list in order; "becomes": null removes it.
"""
import json
import sys

actions_path, src, dst = sys.argv[1:4]
actions = json.load(open(actions_path, encoding="utf-8"))
raw = open(src, "rb").read()
data = json.loads(raw.decode("utf-8"))
dump = lambda d: (json.dumps(d, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
assert dump(data) == raw, "the base file does not round-trip byte for byte"
existing = [a for a in actions if "add" not in a]
refs = [(p["id"], r) for p in data["policies"] for r in p.get("real_world_refs") or []]
assert [(i, r.get("instrument"), r.get("url") or "") for i, r in refs] == [(a["policy"], a["instrument"], a["url"]) for a in existing], "references changed since the check"
new = {}
for a in existing:
    if a["becomes"] is not None:
        new.setdefault(a["policy"], []).append(a["becomes"])
for a in actions:
    if "add" in a:
        new.setdefault(a["policy"], []).append(a["add"])
for p in data["policies"]:
    if p["id"] in new:
        p["real_world_refs"] = new[p["id"]]
    elif p.get("real_world_refs"):  # an empty list that was already there stays
        p.pop("real_world_refs")
open(dst, "wb").write(dump(data))
