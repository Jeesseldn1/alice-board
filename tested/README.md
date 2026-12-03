# tested/

Every block, category and pack tested so far. **All results: 0 hits. No FOUND_SECRET file exists.**

- [TESTED_SUMMARY.md](TESTED_SUMMARY.md) - summary table (category, templates, candidates, derivation path/gap, date, result) generated from [runs.csv](runs.csv). NG4/NG5 are shown as of the archive build; NG5 was **still running** and is marked *in progress*.
- [eliminated_tally_2026-11-28.md](eliminated_tally_2026-11-28.md) - the original hand-written tally (gated vs fully-derived classes, overlaps, caveats).
- `packs/<name>/` - one folder per pack/family: README/RUN/manifest files in plain text, plus `<name>_templates_and_logs.tar.gz` with every template file and small log. Templates are slot specifications (e.g. `13-14: perm monnaie pierre`), not written-out phrases.
- `logs/` - `searches.log` (JSON lines, one per run; the master log, counts and hit flags only), NG progress files (`ng1_progress.txt`, `ng4.out`, `ng5.out`), per-directory logs.
- `top_level_runs/` - early template files and run outputs from the box root.
- `wordlists/` - the official BIP39 French and English lists (public).

Clock note: `searches.log` Nov entries are UTC; 3-4 Dec entries and the NG progress files use the box-local clock (UTC+6:30), i.e. add 1h30 for SGT.
Mode note: *gated* runs trust clue 9's eight checksum words; *derived* runs do not.
