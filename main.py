"""Emit the entry text: a lean Node program (main.mjs) that dedupes
CSV rows in one pass -- header once unchanged, exact duplicate data
rows removed keeping first occurrence and order, whole-line compare.
"""
import os

ENTRY = """// main.mjs -- CSV dedupe, one linear pass, whole lines only.
// Header once unchanged; exact duplicates drop out, first
// occurrence and order kept; one trailing empty line ignored;
// output lines end in a newline. No parsing/regex: one split,
// Set O(1) checks, sync fs; CRLF intact. O(rows) time.
import * as fs from 'node:fs';

fs.mkdirSync('/output', { recursive: true });
for (const name of fs.readdirSync('/input')) {
  if (!name.endsWith('.in')) continue;
  const lines = fs.readFileSync('/input/' + name, 'utf8').split('\\n');
  if (lines.at(-1) === '') lines.pop(); // trailing empty line
  const seen = new Set(), kept = [];
  for (const line of lines) {
    const before = seen.size; // header first in: printed once,
    seen.add(line);           // a row equal to it is a dupe.
    if (seen.size !== before) kept.push(line); // first wins
  }
  fs.writeFileSync('/output/' + name.slice(0, -3) + '.out',
    kept.length ? kept.join('\\n') + '\\n' : '');
}
"""


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
