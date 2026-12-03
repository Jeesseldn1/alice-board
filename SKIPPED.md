# Skipped on purpose

- **Secrets:** any file named FOUND*/secret*, `.enc`, `.pem`, `.key`, `.env` (including `encrypt_review/` test fixtures and `nogate_c/FOUND_test.txt`). No seed phrase, hit-file content, password, one-time code, PIN, token or vault reference is stored. Third-party email addresses and phone-number patterns found in research notes were replaced by `[email-redacted]` / `[phone-redacted]`.
- **Compiled binaries and caches:** `fastsolve`, `nogate_c`, `nogate_batch`, `.so`, `.pyc`, `__pycache__`, `audit_kernel/.venv` (86 MB of Python packages), `blocks.bin` / `*_bins/` (about 90 MB of generated candidate blocks; rebuild with the run scripts).
- **Duplicates / archives:** the `*.tar.gz` pack copies at the box root (their contents are archived per pack under `tested/packs/`), `everand/raw/` (79 MB: the original Telegram screenshots, identical in content to `everand/pages/`).
- **Large media:** `btcfr.mp4` (7.7 MB) and `audiobook_sample_audiolibrix.mp3` (1.7 MB) video/audio; `xbook_demo.pdf`.
- **Personal photos of private individuals:** LinkedIn profile photo of Mehdi Labbani and other people photos in the agents' asset folders (`/workspace/richot/assets`).
- **Not Alice material:** other puzzles and projects under /workspace (open-crypto-puzzles, gsmg, etc.).
- **Images were recompressed** (JPEG, max width 1400-1800 px) to keep the repo small; originals remain on the box.
- **Chat transcripts before 4 Dec** could not be read with the transcript tools; daily records for 12-19 Nov rely on STATE_NOW.md, logs, the tally and the hypotheses file.
