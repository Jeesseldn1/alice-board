# W1A — risk-A no-gate check on the W1 set (27 Nov 2026)

Same 48 templates / 3,840 phrases as W1, but every candidate is address-derived with
`nogate.py` (PBKDF2 + BIP84) and **no clue-9 checksum gate**.

Never prints a phrase. On a match: FOUND_SECRET.txt (chmod 600) + label only.
Do not run until the user says go.
