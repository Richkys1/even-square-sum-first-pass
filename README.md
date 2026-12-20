# First-to-Pass Even-Square Sum

[![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/Richkys1/even-square-sum-first-pass/rank.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/Richkys1/even-square-sum-first-pass/reward.svg)](https://make.fun/c/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c)

Reads the single `/input/<id>.in` file — one line of space-separated
integers, up to half a million of them and up to 1,000 digits each —
and writes the sum of the squares of the even ones to
`/output/<id>.out`. Negative evens count, zero adds nothing, and the
arithmetic is exact Python big-int throughout.

The one trick worth mentioning: parity comes from the last digit, so
an odd 1,000-digit monster is skipped without ever converting it.
Only the evens go through `int()` and get squared.

Run it the way the grader does:

```sh
python3 -P -s main.py
```
