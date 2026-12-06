#!/usr/bin/env python3
"""F6 streaming runner: emit distinct 1-12 lists, batch against SETTLED 13-24, drive hunt.fastsolve.

BUILD-ready. Do NOT start a search unless the user said go.
  --gate-only   checksum gate only (no PBKDF2 / address derive). Safe for throughput benches.
  --max-shards N
  --shard-lists N   lists per shard (default 400)
Never prints a 24-word phrase. On address match writes FOUND_SECRET.txt (mode 600) only.
"""
from __future__ import annotations
import argparse, array, hashlib, json, os, struct, subprocess, sys, time, unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(HERE))
import hunt
from held import S1314, S1516, S17, S1819, S2021, HELD_WORDS, nf
from enumerate_lists import VARIANTS, iter_word_lists, packed_to_words, iter_packed_lists

TARGET = hunt.TARGET
FINAL = "win"

def fold(s):
    return hunt.fold(s)

def sh(pos):
    return (23 - pos) * 11

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("variant", choices=list(VARIANTS))
    ap.add_argument("--pack-dir", type=Path, help="variant pack dir (progress + log); default f6_packs/<variant>")
    ap.add_argument("--shard-lists", type=int, default=400)
    ap.add_argument("--max-shards", type=int, default=0, help="0 = all")
    ap.add_argument("--gate-only", action="store_true", help="no address derivation (throughput / dry gate)")
    ap.add_argument("--path", default="m/84'/0'/0'/0/0")
    ap.add_argument("--gap", type=int, default=1)
    ap.add_argument("--password-file", default="")
    ap.add_argument("--force-restart", action="store_true")
    ap.add_argument("--expected-lists", type=int, default=0, help="sanity check (0=skip)")
    args = ap.parse_args()

    label_prefix = VARIANTS[args.variant][0]
    pack = args.pack_dir or (ROOT / "f6_packs" / args.variant)
    pack.mkdir(parents=True, exist_ok=True)
    progress_path = pack / "progress.json"
    log_path = pack / "searches.log"
    # Also append a summary line to ROOT searches.log per completed shard

    L = hunt.Lists()
    sb, sc = hunt.gate_staff(L)
    passphrase = ""
    if args.password_file and os.path.isfile(args.password_file):
        passphrase = open(args.password_file, encoding="utf-8").read().strip()

    # Prebuild held option tables: list of (frozenset_words, contrib_int)
    def contrib_pair(p0, words):
        v = 0
        for j, w in enumerate(words):
            i = L.frmap[fold(w)] if p0 + j <= 21 else L.enmap[fold(w)]
            v |= i << sh(p0 + j)
        return frozenset(map(nf, words)), v

    H1314 = [contrib_pair(13, ab) for ab in S1314]
    H1516 = [contrib_pair(15, ab) for ab in S1516]
    H17 = [(frozenset([nf(w)]), L.frmap[fold(w)] << sh(17)) for w in S17]
    H1819 = [contrib_pair(18, ab) for ab in S1819]
    H2021 = [contrib_pair(20, ab) for ab in S2021]
    c22 = L.enmap[fold("open")] << sh(22)
    c23 = L.enmap[fold("always")] << sh(23)
    base_tail = c22 | c23

    def expand_list(twelve):
        """Yield full-23 contrib ints for one 1-12 list (no-repeat against held)."""
        ws = [nf(w) for w in twelve]
        if len(set(ws)) != 12:
            return
        used0 = set(ws)
        base12 = 0
        for j, w in enumerate(ws):
            base12 |= L.frmap[fold(w)] << sh(j + 1)
        base = base12 | base_tail
        for s14, c14 in H1314:
            if used0 & s14: continue
            u1 = used0 | s14
            for s16, c16 in H1516:
                if u1 & s16: continue
                u2 = u1 | s16
                for s17, c17 in H17:
                    if u2 & s17: continue
                    u3 = u2 | s17
                    for s19, c19 in H1819:
                        if u3 & s19: continue
                        u4 = u3 | s19
                        for s21, c21 in H2021:
                            if u4 & s21: continue
                            yield base | c14 | c16 | c17 | c19 | c21

    # Resume state
    state = {"variant": args.variant, "done_lists": 0, "done_shards": 0, "combos": 0, "hits": 0, "matched": False}
    if progress_path.exists() and not args.force_restart:
        state.update(json.loads(progress_path.read_text()))
        print("resume: done_lists=%d done_shards=%d" % (state["done_lists"], state["done_shards"]), flush=True)

    # fastsolve path
    exe = os.path.join(ROOT, "fastsolve")
    if not os.path.isfile(exe):
        # try build
        src = os.path.join(ROOT, "fastsolve.c")
        subprocess.check_call(["cc", "-O3", "-pthread", "-o", exe, src])
    expected = [0] * 8
    for w in hunt.AUTHOR_EIGHT:
        i = L.enmap[w]
        expected[i >> 8] = i & 255

    def run_blob(contribs):
        """Drive hunt.run_fast with a flat list of full-23 contrib ints."""
        if not contribs:
            return []
        # Cap per C call to avoid huge mallocs / segfaults on some builds
        CAP = 500_000
        hits = []
        for i in range(0, len(contribs), CAP):
            chunk = contribs[i:i+CAP]
            hits.extend(hunt.run_fast(L, [chunk], 0, sb, sc, quiet=True))
        return hits

    def handle_hits(hits):
        if args.gate_only or not hits:
            return False
        path_tmpl = args.path if "{i}" in args.path else "m/84'/0'/0'/0/{i}"
        for idxs in hits:
            mn = " ".join(L.en[i] for i in idxs) + " " + FINAL
            addrs = hunt.derive_addresses(mn, path_tmpl, args.gap, passphrase)
            for i, ad in enumerate(addrs):
                if ad == TARGET:
                    for dest in (os.path.join(os.path.expanduser("~"), "FOUND_SECRET.txt"),
                                 str(pack / "FOUND_SECRET.txt"),
                                 os.path.join(ROOT, "FOUND_SECRET.txt")):
                        fd = os.open(dest, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
                        with os.fdopen(fd, "w") as f:
                            f.write(mn + "\n")
                    print("\nADDRESS MATCH at index %d (phrase saved, not printed)" % i, flush=True)
                    return True
        return False

    # Stream lists
    t_all = time.time()
    shard_i = 0
    lists_in_shard = []
    combos_in_shard = []
    total_lists_seen = 0
    skip = state["done_lists"]
    expected = args.expected_lists

    def flush_shard():
        nonlocal shard_i, lists_in_shard, combos_in_shard
        if not combos_in_shard:
            lists_in_shard = []
            return False
        shard_i += 1
        label = "%s_shard%06d" % (label_prefix, shard_i)
        t0 = time.time()
        ncombo = len(combos_in_shard)
        hits = run_blob(combos_in_shard)
        secs = time.time() - t0
        rate = ncombo / secs if secs > 0 else 0
        matched = handle_hits(hits)
        rec = {
            "time": time.strftime("%Y-%m-%d %H:%M:%S"),
            "label": label,
            "variant": args.variant,
            "lists": len(lists_in_shard),
            "combinations": ncombo,
            "engine": "C",
            "seconds": round(secs, 2),
            "rate": int(rate),
            "hits": len(hits),
            "address_match": bool(matched),
            "gate_only": bool(args.gate_only),
        }
        with open(log_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec) + "\n")
        with open(os.path.join(ROOT, "searches.log"), "a", encoding="utf-8") as f:
            f.write(json.dumps({**rec, "template": "stream:%s" % args.variant}) + "\n")
        state["done_lists"] += len(lists_in_shard)
        state["done_shards"] = shard_i
        state["combos"] = state.get("combos", 0) + ncombo
        state["hits"] = state.get("hits", 0) + len(hits)
        state["matched"] = state.get("matched", False) or matched
        state["last_rate"] = int(rate)
        progress_path.write_text(json.dumps(state, indent=1))
        pct = (" (%.2f%%)" % (100.0 * state["done_lists"] / args.expected_lists)) if (args.variant.startswith("f4_") and args.expected_lists) else ""
        print("\r%s %d lists%s | shard %d | %d combos @ %.0f/s | hits %d   " % (
            label_prefix, state["done_lists"], pct, shard_i, ncombo, rate, state["hits"]), end="", flush=True)
        lists_in_shard = []
        combos_in_shard = []
        return matched

    print("streaming %s (skip first %d lists) shard_lists=%d gate_only=%s" % (
        args.variant, skip, args.shard_lists, args.gate_only), flush=True)

    for twelve in iter_word_lists(args.variant):
        total_lists_seen += 1
        if total_lists_seen <= skip:
            continue
        lists_in_shard.append(twelve)
        combos_in_shard.extend(expand_list(twelve))
        if len(lists_in_shard) >= args.shard_lists:
            if flush_shard():
                print("\nHIT — stopping.")
                break
            if args.max_shards and shard_i >= args.max_shards:
                break

    else:
        # final partial shard
        if lists_in_shard and not (args.max_shards and shard_i >= args.max_shards):
            flush_shard()

    print(flush=True)
    if expected and state["done_lists"] not in (expected, skip) and not args.max_shards:
        # only warn when full run intended
        if state["done_lists"] != expected:
            print("NOTE: done_lists=%d expected=%d" % (state["done_lists"], expected), flush=True)
    elapsed = time.time() - t_all
    print("DONE %s lists=%d shards=%d combos=%d hits=%d wall=%.1fs last_rate=%s/s" % (
        args.variant, state["done_lists"], state["done_shards"], state.get("combos", 0),
        state.get("hits", 0), elapsed, state.get("last_rate")), flush=True)
    if state.get("matched"):
        print("ADDRESS MATCH recorded (FOUND_SECRET.txt).")
    return 0

if __name__ == "__main__":
    try:
        sys.exit(main() or 0)
    except BrokenPipeError:
        sys.exit(0)
