# Fastest CSV Dedupe Sprint in Node

[![bounty](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/TINYIUS/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/TINYIUS/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Entry for the make.fun bounty
[u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96).

`main.py` writes the entry text: a short Node program (`main.mjs`) that
reads each `/input/<id>.in` CSV and writes `/output/<id>.out` with the
header printed once unchanged and exact duplicate data rows removed,
keeping the first occurrence in original order. Rows are compared as
whole lines in a single linear pass with a `Set` for O(1) duplicate
checks; one trailing empty line is ignored and every output line ends
in a newline.
