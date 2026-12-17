# JSON Cleanup Sprint: One Program, Perfect Output

[![make.fun](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![rank](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/linjiangyu52-coder/json-cleanup-sprint-p435/rank.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)
[![reward](https://make.fun/badge/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88/linjiangyu52-coder/json-cleanup-sprint-p435/reward.svg)](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88)

Entry for the make.fun competition
[JSON Cleanup Sprint: One Program, Perfect Output](https://make.fun/bounty/u-kiencx-json-cleanup-sprint-one-program-perfect-7c6c2a88).

`main.py` writes one text to `/output/entry.txt`: the source of a Node.js 22
program (standard library only) that reads a JSON array of records from
stdin, keeps the first record for each `id` in a single `Map` pass, sorts the
survivors by ascending numeric id with a direct comparison (exact for
negatives and large safe integers), and writes the resulting JSON array to
stdout with every field of each surviving record preserved. An empty array
in gives an empty array out.

## License

MIT
