#!/usr/bin/env python3
"""Regenerate every chart, TESTED_SUMMARY.md and the auto-stats block of ARTICLE.md.

Reads:   tested/runs.csv , hypotheses/hypotheses.csv
Writes:  charts/*.png , tested/TESTED_SUMMARY.md , the block between
         <!-- AUTO-STATS:START --> and <!-- AUTO-STATS:END --> in ARTICLE.md

Usage (from anywhere):  python3 tools/make_charts.py
Needs:  python3 + matplotlib   (pip install matplotlib)
Update flow: edit tested/runs.csv (add a row per finished run) or hypotheses/hypotheses.csv,
run this script, then `git add -A && git commit && git push`. The article embeds charts/*.png
by path, so the new pictures and numbers show up in ARTICLE.md automatically.
Never put seed phrases or secrets in these CSV files.
"""
import csv, os, re, collections, datetime
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def P(*a): return os.path.join(ROOT, *a)
runs = list(csv.DictReader(open(P("tested", "runs.csv"), encoding="utf-8")))
hyps = list(csv.DictReader(open(P("hypotheses", "hypotheses.csv"), encoding="utf-8")))
for r in runs:
    r["n"] = int(float(r["candidates"] or 0))
done = [r for r in runs if r["counts_in_total"] == "yes" and r["status"] == "complete"]
inprog = [r for r in runs if r["status"] == "in progress"]
incomplete = [r for r in runs if r["status"].startswith("incomplete")]
os.makedirs(P("charts"), exist_ok=True)
GATED, DERIVED = "#1f77b4", "#d62728"
def fmt(n):
    for v, s in ((1e12, "T"), (1e9, "B"), (1e6, "M"), (1e3, "k")):
        if n >= v: return f"{n/v:.2f}{s}"
    return str(int(n))
# 1. candidates per category (log scale), split by engine mode
cat = collections.defaultdict(lambda: {"gated": 0, "derived": 0})
for r in done + inprog: cat[r["category"]][r["engine_mode"]] += r["n"]
items = sorted(cat.items(), key=lambda kv: sum(kv[1].values()))
fig, ax = plt.subplots(figsize=(11, 0.55 * len(items) + 2))
for i, (k, v) in enumerate(items):
    if v["gated"]: ax.barh(i - 0.18, v["gated"], 0.36, color=GATED)
    if v["derived"]: ax.barh(i + 0.18, v["derived"], 0.36, color=DERIVED)
    for off, key in ((-0.18, "gated"), (0.18, "derived")):
        if v[key]: ax.text(v[key] * 1.15, i + off, fmt(v[key]), va="center", fontsize=7)
ax.set_yticks(range(len(items))); ax.set_yticklabels([k[:62] for k, _ in items], fontsize=8)
ax.barh([], [], color=GATED, label="gated (clue-9 fingerprint check)"); ax.barh([], [], color=DERIVED, label="fully derived (every address computed)")
ax.set_xscale("log"); ax.set_xlabel("candidate phrases tested (log scale) - every result: 0 hits")
ax.set_title("Alice hunt: candidates tested per category"); ax.legend(loc="lower right", fontsize=8)
fig.tight_layout(); fig.savefig(P("charts", "candidates_by_category.png"), dpi=130); plt.close(fig)
# 2. cumulative by day
days = sorted({r["date_sgt"] for r in done + inprog})
fig, ax = plt.subplots(figsize=(10, 5))
for mode, col, lab in (("gated", GATED, "gated"), ("derived", DERIVED, "fully derived")):
    cum, xs, ys = 0, [], []
    for d in days:
        cum += sum(r["n"] for r in done + inprog if r["engine_mode"] == mode and r["date_sgt"] == d)
        xs.append(datetime.date.fromisoformat(d)); ys.append(max(cum, 1))
    ax.step(xs, ys, where="post", color=col, label=lab, lw=2)
    ax.plot(xs, ys, "o", color=col, ms=3)
ax.set_yscale("log"); ax.set_ylabel("cumulative candidates tested (log)"); ax.set_title("Cumulative candidates tested, by day (date = run date, SGT)")
ax.grid(alpha=.3, which="both"); ax.legend(); fig.autofmt_xdate(); fig.tight_layout()
fig.savefig(P("charts", "cumulative_tested_by_day.png"), dpi=130); plt.close(fig)
# 3. hypotheses by status (+ origin)
st = collections.Counter(h["status"] for h in hyps)
orig = collections.defaultdict(collections.Counter)
for h in hyps: orig[h["status"]][h["origin"].split()[0]] += 1
labels = [k for k, _ in st.most_common()]
fig, ax = plt.subplots(figsize=(9, 4.5))
bot = [0] * len(labels)
for o, col in (("user", "#2ca02c"), ("assistant", "#9467bd")):
    vals = [orig[k][o] for k in labels]
    ax.bar(labels, vals, bottom=bot, color=col, label=f"from {o}")
    bot = [a + b for a, b in zip(bot, vals)]
for i, v in enumerate(bot): ax.text(i, v + .3, str(v), ha="center")
ax.set_ylabel("hypotheses"); ax.set_title(f"Hypotheses by status ({len(hyps)} total)")
plt.setp(ax.get_xticklabels(), rotation=20, ha="right", fontsize=8); ax.legend(); fig.tight_layout()
fig.savefig(P("charts", "hypotheses_by_status.png"), dpi=130); plt.close(fig)
# 4. runs per day (how many separate runs were logged)
cnt = collections.Counter(r["date_sgt"] for r in done + inprog)
ds = sorted(cnt)
fig, ax = plt.subplots(figsize=(10, 4))
ax.bar([d[5:] for d in ds], [cnt[d] for d in ds], color="#7f7f7f")
ax.set_ylabel("run records in tested/runs.csv"); ax.set_title("Run records per day (MM-DD)"); plt.setp(ax.get_xticklabels(), rotation=60, fontsize=7)
fig.tight_layout(); fig.savefig(P("charts", "runs_per_day.png"), dpi=130); plt.close(fig)
# ---- TESTED_SUMMARY.md
tot_g = sum(r["n"] for r in done if r["engine_mode"] == "gated")
tot_d = sum(r["n"] for r in done if r["engine_mode"] == "derived")
L = ["# TESTED SUMMARY - everything tested so far (all results: 0 hits)", "",
     "Generated by `tools/make_charts.py` from [runs.csv](runs.csv). Do not edit by hand; edit runs.csv and re-run.", "",
     f"- Complete runs counted: **{len(done)}**; gated candidates **{tot_g:,}** ({fmt(tot_g)}), fully derived candidates **{tot_d:,}** ({fmt(tot_d)}).",
     "- *gated* = every candidate fingerprint-checked against clue 9's eight last-words (hunt.py --fast / C engine); addresses derived only for survivors. A 0 here clears the set only if clue 9 is trusted.",
     "- *fully derived* = no gate; every candidate's address was computed at m/84'/0'/0'/0/(0..gap-1) and compared to the target. These are unconditional.",
     "- Words 22-24 = `open always win` in every run. No hit and no FOUND_SECRET file exists anywhere.",
     "- Dates are SGT. Counts of 'candidates' = template combinations (phrases). Not de-duplicated except where `counts_in_total` = no.", "",
     "## By category", "", "| Category | Runs | Candidates gated | Candidates derived |", "|---|---:|---:|---:|"]
for k, v in sorted(cat.items(), key=lambda kv: -sum(kv[1].values())):
    n = sum(1 for r in done + inprog if r["category"] == k)
    L.append(f"| {k} | {n} | {v['gated']:,} | {v['derived']:,} |")
L += ["", "## Every run", "", "| Run | Category | Mode | Date (SGT) | Templates | Candidates | Derivation path / gap | Result | Status |", "|---|---|---|---|---|---:|---|---|---|"]
for r in sorted(runs, key=lambda r: (r["date_sgt"], r["run_id"])):
    L.append(f"| {r['run_id']} | {r['category']} | {r['engine_mode']} | {r['date_sgt']} | {r['templates'] or '-'} | {r['n']:,} | {r['derivation']}{'' if r['gap']=='1' else ' gap '+r['gap']} | {r['result']} | {r['status']} |")
L += ["", "## In progress / not counted", ""]
for r in inprog + [x for x in runs if x["status"].startswith("pending")] + incomplete:
    L.append(f"- **{r['run_id']}** - {r['status']}: {r['n']:,} candidates so far/planned. {r['notes']}")
open(P("tested", "TESTED_SUMMARY.md"), "w", encoding="utf-8").write("\n".join(L) + "\n")
# ---- ARTICLE auto-stats block
art = P("ARTICLE.md")
if os.path.exists(art):
    s = open(art, encoding="utf-8").read()
    stats = ("<!-- AUTO-STATS:START -->\n"
             f"*Auto-generated by `tools/make_charts.py` on {datetime.date.today().isoformat()}.*\n\n"
             f"- Finished test runs recorded: **{len(done)}**\n"
             f"- Candidate phrases checked with the quick fingerprint check (\"gated\"): **{tot_g:,}** (about {fmt(tot_g)})\n"
             f"- Candidate phrases fully checked, address and all (\"derived\"): **{tot_d:,}** (about {fmt(tot_d)})\n"
             f"- Hits so far: **0**\n"
             f"- Ideas (hypotheses) written down: **{len(hyps)}**; "
             + ", ".join(f"{k}: {v}" for k, v in st.most_common()) + "\n"
             + (f"- Still running when last updated: {', '.join(r['run_id'] for r in inprog)}\n" if inprog else "")
             + "\n![Candidates per category](charts/candidates_by_category.png)\n\n"
             "![Cumulative tested by day](charts/cumulative_tested_by_day.png)\n\n"
             "![Hypotheses by status](charts/hypotheses_by_status.png)\n\n"
             "![Runs per day](charts/runs_per_day.png)\n"
             "<!-- AUTO-STATS:END -->")
    s2 = re.sub(r"<!-- AUTO-STATS:START -->.*?<!-- AUTO-STATS:END -->", lambda m: stats, s, flags=re.S)
    open(art, "w", encoding="utf-8").write(s2)
print("charts + summary updated;", len(done), "complete runs;", f"gated={tot_g:,} derived={tot_d:,}")
