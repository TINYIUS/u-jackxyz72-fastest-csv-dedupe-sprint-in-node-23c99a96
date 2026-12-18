"""Write the entry text: a short Node program (main.mjs) that deduplicates
CSV rows -- header printed once unchanged, exact duplicate data rows
removed keeping the first occurrence, rows compared as whole lines.
"""
import os

ENTRY = """// main.mjs -- dedupe CSV rows in one linear pass.
// Rows are whole lines (no field parsing): header printed once
// unchanged, exact duplicate data rows drop out, first occurrence
// and order win, one trailing empty line ignored, every output
// line ends in a newline. Set = O(1) checks; sync fs, no streams.
import { readdirSync, readFileSync, writeFileSync, mkdirSync } from 'node:fs';

mkdirSync('/output', { recursive: true });
for (const f of readdirSync('/input')) {
  if (!f.endsWith('.in')) continue;
  const lines = readFileSync('/input/' + f, 'utf8').split('\\n');
  if (lines.at(-1) === '') lines.pop(); // ignore one trailing empty line
  const seen = new Set(); // header lands here first, so it prints once
  const out = [];
  for (const line of lines) {
    if (seen.has(line)) continue;
    seen.add(line);
    out.push(line);
  }
  const text = out.length ? out.join('\\n') + '\\n' : '';
  writeFileSync('/output/' + f.slice(0, -3) + '.out', text);
}
"""

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
