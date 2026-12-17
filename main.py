"""Write the JSON cleanup program (Node.js 22) to /output/entry.txt.

The program reads a JSON array of records from stdin, keeps the first
record for each id, sorts the survivors by ascending numeric id, and
writes the resulting JSON array to stdout with every field preserved.
"""

from pathlib import Path

ENTRY = """// JSON cleanup: first record per id wins; later duplicates are
// dropped whole and every field of a survivor is kept untouched.
const fs = require("node:fs");

// Valid JSON in; an empty stream counts as an empty array.
const input = fs.readFileSync(0, "utf8").trim();
const records = input === "" ? [] : JSON.parse(input);

// One pass indexing the first record for each numeric id.
const firstById = new Map();
for (const record of records) {
  if (!firstById.has(record.id)) firstById.set(record.id, record);
}

// Direct comparison orders negatives and large safe integers
// exactly: no string order, no subtraction rounding at the limits.
function compareIds(a, b) {
  if (a.id < b.id) return -1;
  if (a.id > b.id) return 1;
  return 0;
}

const cleaned = [...firstById.values()].sort(compareIds);
process.stdout.write(JSON.stringify(cleaned) + "\\n");
"""


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
