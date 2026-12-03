#!/usr/bin/env python3
"""risk-A: derive the target address for EVERY candidate in a template, WITHOUT the clue-9 checksum gate.
Purpose: insure against the author having computed the 8 checksum words from a slightly different prefix,
which would make the true phrase invisible to the gated --fast search.

SECURITY: never prints or logs a phrase or any French/English word of a candidate. On a match it writes ONLY
to FOUND_SECRET.txt (chmod 600) and prints the label. searches.log gets label + counts + address_match only.
Usage: python3 nogate.py TEMPLATE --label LABEL [--path P] [--gap N]
"""
import os, sys, json, time, itertools, hashlib, argparse
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import hunt as H

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("template")
    ap.add_argument("--label", default="")
    ap.add_argument("--path", default="m/84'/0'/0'/0/{i}")
    ap.add_argument("--gap", type=int, default=1)
    ap.add_argument("--passphrase", default="")
    ap.add_argument("--target", default=H.TARGET)
    a = ap.parse_args()

    L = H.Lists()
    blocks, final = H.parse_template(L, a.template, None)
    if not final:
        sys.exit("no 24th word: template needs a line  24: win")
    if isinstance(final, str):
        final = [final]
    finals = [w.lower() for w in final]
    # No 'seq' streaming support needed for W1 templates; refuse if present.
    if any(b[2] == "seq" and b[3] is None for b in blocks):
        sys.exit("nogate.py does not support streamed 'seq' templates")

    base = 0
    lists = []
    for p0, p1, kind, opts, contribs in blocks:
        if len(contribs) == 1:
            base |= contribs[0]
        else:
            lists.append(contribs)

    secret_path = os.path.join(HERE, "FOUND_SECRET.txt")
    t0 = time.time()
    tested = 0
    matched = False
    for combo in itertools.product(*lists) if lists else [()]:
        v = base
        for c in combo:
            v |= c
        idxs = [(v >> ((23 - p) * 11)) & 2047 for p in range(1, 24)]
        for fin in finals:
            mn = " ".join(L.en[i] for i in idxs) + " " + fin
            if a.target in H.derive_addresses(mn, a.path, a.gap, a.passphrase):
                # write ONLY to the private file; never print/log the phrase
                fd = os.open(secret_path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
                with os.fdopen(fd, "w") as f:
                    f.write(mn + "\n")
                matched = True
                break
        tested += 1
        if matched:
            break

    secs = round(time.time() - t0, 3)
    # log WITHOUT any phrase
    rec = {"time": time.strftime("%Y-%m-%d %H:%M:%S"), "label": a.label or "",
           "template": os.path.basename(a.template), "combinations": tested, "tested": tested,
           "checksum_required": False, "engine": "python-nogate", "seconds": secs,
           "address_match": bool(matched)}
    with open(os.path.join(HERE, "searches.log"), "a") as f:
        f.write(json.dumps(rec) + "\n")
    if matched:
        print("ADDRESS MATCH for label %s (phrase saved to FOUND_SECRET.txt, 600, NOT printed)" % a.label)
    # else: print nothing sensitive
    sys.exit(0)

if __name__ == "__main__":
    main()
