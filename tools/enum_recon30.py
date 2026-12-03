#!/usr/bin/env python3
"""Enumerate exact-12 word rosters from 7 interior pictures + cover.
Analysis only. No seeds. Counts by eye from visual_audit_clue10.
"""
from itertools import combinations
from collections import defaultdict, Counter

# Per-picture prints in reading order (lemma, count_in_picture).
# Feminine-only forms map to lemma with flag fem.
# Plural-only forms map to lemma with flag pl.
# Reserved for other slots: energie, physique (20-21), monnaie, pierre (13-14 cover).
RESERVED = {"energie", "physique", "monnaie", "pierre"}

# page -> list of (lemma, multiplicity_in_this_picture, flags)
# flags: set of {'pl_only','fem_only','credit'}
# For mixed outil: lemma outil with multiplicity 3 (2 pl + 1 sg) — not pl_only.
# Plural-only words that never appear singular: million, minute, opinion, achat, passion, noble
PICS = {
  17:  [("echelle",1,set()), ("mondial",1,{"fem_only"}), ("energie",1,set()), ("source",1,{"credit"})],
  24:  [("mesure",1,set())],
  25:  [],  # mesure caption borderline — OUT as caption per audit default
  37:  [("energie",6,set()), ("libre",1,set())],
  41:  [("sequence",1,set())],
  50:  [("outil",3,set()), ("nombreux",1,set())],  # outils×2 + outil×1 → mixed
  95:  [("ampleur",1,set()), ("mesure",1,set()), ("source",1,{"credit"})],
  116: [("source",1,set()), ("energie",5,set()), ("fossile",1,set()), ("travail",1,set()),
        ("manuel",1,set()), ("physique",1,set()), ("futur",2,{"fem_only"})],
  151: [("bilan",2,set()), ("million",1,{"pl_only"})],
  154: [],  # German only
  158: [("indice",1,set()), ("baguette",3,set()), ("travail",2,set()), ("acheter",2,set()),
        ("minute",1,{"pl_only"}), ("source",1,{"credit"})],
  165: [("pluie",1,set()), ("soleil",1,set())],
  244: [("achat",1,{"pl_only"}), ("opinion",1,{"pl_only"}), ("passion",1,{"pl_only"}),
        ("joindre",1,set()), ("metier",1,set())],
  291: [("automne",1,set()), ("hiver",1,set()), ("noble",1,{"pl_only"}),
        ("eleve",1,set()), ("silence",1,set()), ("parole",1,set()),
        ("recevoir",1,set()), ("donner",1,set())],
  # wordless
  5: [], 22: [], 67: [], 74: [],
}

# Accent-free for matching our templates (already ascii in many files)
ACCENT = {
  "echelle":"échelle", "energie":"énergie", "sequence":"séquence",
  "metier":"métier", "eleve":"élève", "physique":"physique",
}

def accent(w):
  return ACCENT.get(w, w)

INTERIOR = sorted(PICS.keys())
CLASSIC = [17,37,116,151,158,165,244]
LATER = {24,25,41,50,95}  # hunter-flagged later; p22/p67 also later but wordless

def build_global_counts(pages, credits_in=True):
  """lemma -> {pages: set, total, max_in_one, pl_only_everywhere, fem_only_everywhere, has_sg}"""
  info = defaultdict(lambda: {"pages":set(),"total":0,"max_in":0,"pl_flags":[],"fem_flags":[],"credit_only":True})
  for p in pages:
    for lemma, mult, flags in PICS[p]:
      if not credits_in and "credit" in flags:
        continue
      info[lemma]["pages"].add(p)
      info[lemma]["total"] += mult
      info[lemma]["max_in"] = max(info[lemma]["max_in"], mult)
      info[lemma]["pl_flags"].append("pl_only" in flags)
      info[lemma]["fem_flags"].append("fem_only" in flags)
      if "credit" not in flags:
        info[lemma]["credit_only"] = False
  return info

def survivors(pages, rule, credits_in=True, reserved=None, scope="global", all_pages=None):
  """Return ordered list of surviving lemmas from the chosen pages in page order.
  rule: H1 | tight | USER | loose
  scope: global (uniqueness over all_pages or INTERIOR) vs subset (over chosen pages only)
  """
  reserved = reserved or RESERVED
  universe = all_pages if all_pages is not None else INTERIOR
  if scope == "subset":
    universe = pages
  ginfo = build_global_counts(universe, credits_in=credits_in)
  # decide which lemmas are killed
  killed = set()
  for lemma, inf in ginfo.items():
    pl_only = all(inf["pl_flags"]) and len(inf["pl_flags"])>0
    fem_only = all(inf["fem_flags"]) and len(inf["fem_flags"])>0
    cross = len(inf["pages"]) > 1
    within = inf["max_in"] > 1
    if rule == "H1":
      # cross-picture repeats out; keep within; keep plural? H1 as used in recon = cross out only
      # From Richot/STATE: H1 = out only if repeated across pictures
      if cross:
        killed.add(lemma)
    elif rule == "loose":
      # plural-only out; cross-picture out (classic LOOSE from visual audit)
      if pl_only or cross:
        killed.add(lemma)
    elif rule == "tight":
      # LOOSE + within out
      if pl_only or cross or within:
        killed.add(lemma)
    elif rule == "USER":
      # within out + plural-only out; cross OK (keep first)
      if pl_only or within:
        killed.add(lemma)
    # fem_only: treated as not exact list form → out for all rules that require exact list
    # (visual audit: mondial/futur are feminine-only)
    if fem_only:
      killed.add(lemma)
  # collect in page order, first appearance
  seen = set()
  out = []
  for p in pages:
    for lemma, mult, flags in PICS[p]:
      if not credits_in and "credit" in flags:
        continue
      if lemma in reserved:
        continue
      if lemma in killed:
        continue
      if lemma in seen:
        continue
      # For USER/H1 with cross allowed, keep first appearance only (already via seen)
      seen.add(lemma)
      out.append(lemma)
  return out

def enumerate_sets(rule, credits_in=True, require_contrib=True, n_pics=7, scope="global"):
  hits = []
  for combo in combinations(INTERIOR, n_pics):
    pages = list(combo)
    words = survivors(pages, rule, credits_in=credits_in, scope=scope)
    if len(words) != 12:
      continue
    if require_contrib:
      # each picture must contribute ≥1 surviving word
      contrib = {p:0 for p in pages}
      # recompute which page each word came from
      seen=set(); ok=True
      ginfo = build_global_counts(pages if scope=="subset" else INTERIOR, credits_in)
      killed=set()
      # reuse survivors but track pages
      reserved=RESERVED
      # mark killed same way
      for lemma,inf in ginfo.items():
        pl_only = all(inf["pl_flags"]) and len(inf["pl_flags"])>0
        fem_only = all(inf["fem_flags"]) and len(inf["fem_flags"])>0
        cross = len(inf["pages"]) > 1
        within = inf["max_in"] > 1
        if rule=="H1" and cross: killed.add(lemma)
        if rule=="loose" and (pl_only or cross): killed.add(lemma)
        if rule=="tight" and (pl_only or cross or within): killed.add(lemma)
        if rule=="USER" and (pl_only or within): killed.add(lemma)
        if fem_only: killed.add(lemma)
      seen=set(); ordered=[]; page_of={}
      for p in pages:
        for lemma,mult,flags in PICS[p]:
          if not credits_in and "credit" in flags: continue
          if lemma in reserved or lemma in killed or lemma in seen: continue
          seen.add(lemma); ordered.append(lemma); page_of[lemma]=p; contrib[p]+=1
      if any(v==0 for v in contrib.values()):
        continue
      words = ordered
    hits.append((tuple(pages), [accent(w) for w in words]))
  return hits

def main():
  report = []
  for rule in ["H1","tight","USER","loose"]:
    for credits_in in [True, False]:
      for scope in ["global","subset"]:
        hits = enumerate_sets(rule, credits_in=credits_in, require_contrib=True, scope=scope)
        key = f"{rule}|credits={'IN' if credits_in else 'OUT'}|scope={scope}"
        # unique strings
        strings = sorted(set(" ".join(w) for _,w in hits))
        # how many use only classic+later vs launch-only
        launch_only = []
        with_later = []
        for pages, words in hits:
          if set(pages) <= set(CLASSIC) | {154,5,22,67,74}:  # launch-ish
            launch_only.append((pages,words))
          if set(pages) & LATER:
            with_later.append((pages,words))
          else:
            launch_only.append((pages,words))
        # dedupe launch counting
        launch_sets = [h for h in hits if not (set(h[0]) & LATER)]
        later_sets = [h for h in hits if set(h[0]) & LATER]
        report.append({
          "key": key, "n_sets": len(hits), "n_unique_strings": len(strings),
          "n_launch_only": len(launch_sets), "n_with_later": len(later_sets),
          "strings": strings[:40],  # cap
          "all_strings": strings,
        })
        print(f"{key}: sets={len(hits)} unique={len(strings)} launch={len(launch_sets)} later={len(later_sets)}")
  # Write full unique strings for USER/H1/loose/tight with credits IN global
  import json
  out = {r["key"]: {"n_sets":r["n_sets"],"n_unique":r["n_unique_strings"],
                    "n_launch":r["n_launch_only"],"n_later":r["n_with_later"],
                    "strings":r["all_strings"]} for r in report}
  with open("/workspace/noizat-hunt/enum_recon30_out.json","w") as f:
    json.dump(out,f,ensure_ascii=False,indent=1)
  print("wrote enum_recon30_out.json")

if __name__ == "__main__":
  main()
