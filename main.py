"""Writes the Node.js JSON-cleanup program text to /output/entry.txt."""

import os

TEXT = """// Keep the first record per id, sort by ascending numeric id, keep all fields.
let s = "";
process.stdin.setEncoding("utf8");
process.stdin.on("data", (d) => { s += d; });
process.stdin.on("end", () => {
  const first = new Map();
  for (const record of JSON.parse(s)) {
    if (!first.has(record.id)) first.set(record.id, record);
  }
  const out = [...first.values()].sort((a, b) => (a.id < b.id ? -1 : 1));
  process.stdout.write(JSON.stringify(out));
});
"""


def main():
    os.makedirs("/output", exist_ok=True)
    target = "/output/entry.txt"
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(TEXT)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
