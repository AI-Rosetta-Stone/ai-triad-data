# t/3950: three links moved

Go: t/3950#5. Lists and result hash: `frozen_t3950.json`. Choice of new homes: t/3939#5.

- `acc-beliefs-144 TENSION_WITH`: target `acc-intentions-090` to `acc-intentions-194`.
- `acc-intentions-150 SUPPORTS`: target `acc-intentions-090` to `acc-intentions-194`.
- `skp-beliefs-215 SUPPORTS skp-beliefs-344`: source to `skp-beliefs-369`.

Checks: three lines change, one field each; 35005 edges before and after; no new link collides with an existing one; committed under the pre-commit guard with no `--no-verify`.

Byte form: rewriting either main's file or this one with `Write-EdgesFile` changes the same 82 `discovered_at` values (`.440Z` to `.44Z`), so this change adds no difference.

Trial merge with the PI's current file (base: their checkout's commit): no conflicts; 35016 edges; result equals their file with the three removed and three added; their 11 added or changed edges are kept; other top-level fields unchanged.
