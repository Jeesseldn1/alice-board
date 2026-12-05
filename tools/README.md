# tools/

- `hunt.py` - hardened production engine (sha256 starts `4bf71a53`). `hunt_8ca1a7da.bak.py` is the previous version. See [VERSIONS.md](VERSIONS.md).
- `nogate.py`, `fastsolve.c` - no-gate Python runner and the C gate engine source.
- `nogate_c/` - C full-derivation engine sources and the NG1-NG5 runners. Build (needs OpenSSL and libsecp256k1 dev headers), from the original layout:
  `gcc -O3 -march=native -o nogate_batch nogate_batch.c -lcrypto -lsecp256k1 -lpthread` (and likewise `nogate_c.c`). v2 (5 Dec 2026) reuses the PBKDF2 seed across the gap; new binaries are best built under new names (`nogate_c_v2`, `nogate_batch_v2`), see `tools/termux/nogate_v2_build.sh` for a phone build. Check the first lines of each .c file for the exact flags used.
- `pack_builders_and_runners/` - pack generators and run scripts, file names prefixed with their original folder (`g25__gen.py` = `g25/gen.py`).
- `analysis_scripts/` - one-off analysis scripts (counts, enumerations).
- `termux/` - paste blocks for phone runs (always run from `~`).
- `make_charts.py` - regenerates `charts/*.png`, `tested/TESTED_SUMMARY.md` and the stats block of `ARTICLE.md` from `tested/runs.csv` and `hypotheses/hypotheses.csv`. Run: `pip install matplotlib && python3 tools/make_charts.py`.

These scripts reference the original box paths (`/workspace/noizat-hunt`) and some expect files not in this archive (wordlists are in `tested/wordlists/`). They are archived for the record. Never run an Alice test unless the owner says go.
