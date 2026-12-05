#!/usr/bin/env python
"""Recompute every reported value from this repository's own artifacts.

Reads only committed artifacts under results/, error_analysis/outputs/ and
qualitative/outputs/, recomputes each metric from the per-utterance predictions
where they are shipped, and compares the result with the reference value
transcribed into PAPER below.

Results are grouped by subject, not by any document's table or section
numbering: this repository ships the runs and their analyses, and the tables
that draw on them are numbered differently in different write-ups.

    python scripts/verify_paper_tables.py            # report to stdout
    python scripts/verify_paper_tables.py --json out.json

Exit status is 0 whatever the outcome: the point is the report. The generative
ERC results, the ProCL-versus-discriminative comparison and the two-axis
ablation have no result files here at all; see PROVENANCE.md.
"""
import argparse, json, os, sys
from collections import Counter, OrderedDict

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EXACT, ROUND = 0.011, 0.061          # |delta| thresholds for the two verdicts

# --------------------------------------------------------------------------
# loading
# --------------------------------------------------------------------------
_cache = {}

def procl(tag):
    """A results/procl run, with acc / W-F1 / Macro-F1 recomputed from scratch."""
    if tag in _cache:
        return _cache[tag]
    d = json.load(open(os.path.join(REPO, "results", "procl", tag + ".json")))
    refs, preds, labs = d["references"], d["predictions"], d["labels"]
    n = len(refs)
    acc = sum(r == p for r, p in zip(refs, preds)) / n * 100
    f1s, sup = [], []
    for c in range(len(labs)):
        tp = sum(r == c and p == c for r, p in zip(refs, preds))
        fp = sum(r != c and p == c for r, p in zip(refs, preds))
        fn = sum(r == c and p != c for r, p in zip(refs, preds))
        pr = tp / (tp + fp) if tp + fp else 0.0
        rc = tp / (tp + fn) if tp + fn else 0.0
        f1s.append(2 * pr * rc / (pr + rc) if pr + rc else 0.0)
        sup.append(sum(r == c for r in refs))
    out = {"acc": acc,
           "wf1": sum(f * s for f, s in zip(f1s, sup)) / sum(sup) * 100,
           "mf1": sum(f1s) / len(f1s) * 100,
           "n": n, "labels": labs, "refs": refs, "preds": preds,
           "per_class": d.get("per_class", {})}
    _cache[tag] = out
    return out

def gen(run):
    """A results/generative run: metrics as dumped (no per-utterance predictions)."""
    key = "gen:" + run
    if key in _cache:
        return _cache[key]
    p = os.path.join(REPO, "results", "generative", run, "all_phase_test_results.json")
    m = json.load(open(p))["final_full"]
    out = {"acc": m["test_final_full_accuracy"] * 100,
           "wf1": m["test_final_full_weighted-f1"] * 100,
           "mf1": m["test_final_full_macro-f1"] * 100}
    _cache[key] = out
    return out

def txt(rel):
    return open(os.path.join(REPO, rel)).read()

# --------------------------------------------------------------------------
# the reported values, as printed
# --------------------------------------------------------------------------
# Each check: (table, row, column, printed value, callable -> repo value)
PAPER = []
A = PAPER.append

def add(table, row, col, printed, fn):
    A((table, row, col, printed, fn))

# ---- dataset statistics (only the test columns are checkable here)
add("dataset", "IEMOCAP", "test utterances", 1623,
    lambda: procl("procl__iemocap__adapted_proto__ctx_aud_vis__seed42")["n"])
add("dataset", "MELD", "test utterances", 2610,
    lambda: procl("procl__meld__adapted_proto__ctx_aud_vis__seed42")["n"])

# ---- published systems beside ours (our rows, W-F1 only)
# Both ProCL rows here are TAKEN FROM TABLE 5, the two-axis ablation over
# learning components and inputs, which measures these configurations and
# prints the same W-F1 for each:
#
#   context + audio, adapted + prototypes  <-  Table 5, "Context + audio"
#       70.98 / 70.85 IEMOCAP, 65.10 / 65.87 MELD. Table 2's last row prints
#       the same pair, so the figure appears in Tables 2, 3 and 5. Backed here
#       by procl__{ds}__adapted_proto__ctx_aud__seed42 (69.94, 63.99).
#
#   context + A/V, adapted + prototypes    <-  Table 5, "Context + audio +
#       visual", the same row as Table 5's "ProCL + adaptation + prototypes":
#       70.55 / 70.57 IEMOCAP, 61.26 / 63.03 MELD. Taken from there into
#       Table 4's reduced-input row and Table 6's baseline as well. Backed here
#       by procl__{ds}__adapted_proto__ctx_aud_vis__seed42 (70.14, 64.58).
#
# The generative + audio row is TAKEN FROM TABLE 1, the generative-results
# table:
#
#   PRC-Emo pipeline + audio descriptors   <-  Table 1, "Ours (ProCL), audio
#       descriptors", generative prompt: 72.27 / 72.19 IEMOCAP, 69.27 / 68.44
#       MELD. Backed here by gen__{ds}__aud__seed42 (71.50, 68.78).
#
# It is not from Table 5, which carries only ProCL variants at 4.46M and 15M
# and no generative row; 72.19 and 68.44 appear nowhere in it. The generative
# + A/V row is taken from no earlier table and reproduces exactly.
#
# The values below are those reported figures, so each carries the same
# divergence from this repository's runs that the row it was taken from carries.
for row, kind, tag, iem, meld in [
    ("ProCL, context + audio", "procl", "adapted_proto__ctx_aud",     70.85, 65.87),
    # taken from Table 5's context + audio + visual row; the same figures go
    # into Table 4's reduced input and Table 6's baseline, per the comment
    # above. No counterpart in Table 1 or Table 2.
    ("ProCL, context + A/V",   "procl", "adapted_proto__ctx_aud_vis", 70.57, 63.03),
    # taken from Table 1's "Ours (ProCL), audio descriptors" row
    ("Generative + audio",     "gen",   "aud",                        72.19, 68.44),
    ("Generative + A/V",       "gen",   "aud_vis",                    69.57, 68.99),
]:
    for ds, v in (("IEMOCAP", iem), ("MELD", meld)):
        if kind == "procl":
            t = f"procl__{ds.lower()}__{tag}__seed42"
            add("published", row, f"{ds} W-F1", v, lambda x=t: procl(x)["wf1"])
        else:
            t = f"gen__{ds.lower()}__{tag}__seed42"
            add("published", row, f"{ds} W-F1", v, lambda x=t: gen(x)["wf1"])

# ---- input-swap control (W-F1)
# No configuration in this control appears in Table 1 or Table 2. The reduced
# ProCL row is TAKEN FROM TABLE 5: its reduced input -- context plus the audio
# and visual cues -- is the configuration of that table's "Context + audio +
# visual" row, which is also its "ProCL + adaptation + prototypes" row, 15M,
# and Table 5's figures are what this row prints: 70.57 IEMOCAP and 63.03 MELD.
#
# The two places are NOT the same run here. Table 5's row is backed by
# procl__{ds}__adapted_proto__ctx_aud_vis__seed42 (W-F1 70.14 and 64.58) and
# this row by c2__procl__{ds}__reduced__seed42 (W-F1 70.45 and 64.95): two
# separate runs of one configuration, with identical context/audio/visual
# settings but different predictions. The reported figure is shared; the
# artifact behind each is not.
#
# The other three rows are as the reported table prints them.
for ds, pr, pf, gr, gf in [("IEMOCAP", 70.57, 69.78, 67.31, 69.57),
                           ("MELD",    63.03, 65.15, 68.29, 68.99)]:
    d = ds.lower()
    add("inputswap", f"{ds} reduced", "ProCL W-F1", pr,
        lambda x=f"c2__procl__{d}__reduced__seed42": procl(x)["wf1"])
    add("inputswap", f"{ds} full",    "ProCL W-F1", pf,
        lambda x=f"c2__procl__{d}__full__seed42":    procl(x)["wf1"])
    add("inputswap", f"{ds} reduced", "Generative W-F1", gr,
        lambda x=f"c2__gen__{d}__reduced__seed42":   gen(x)["wf1"])
    add("inputswap", f"{ds} full",    "Generative W-F1", gf,
        lambda x=f"gen__{d}__aud_vis__seed42":       gen(x)["wf1"])

# ---- McNemar comparisons, delta W-F1 of the seed-42 runs
for row, lo, hi, idelta, mdelta in [
    ("adaptation vs head only",        "frozen_head__ctx_aud_vis", "adapted__ctx_aud_vis",       +0.24, -0.96),
    ("prototypes vs head only",        "frozen_head__ctx_aud_vis", "frozen_proto__ctx_aud_vis",  -1.39, -1.49),
    ("adapt + proto vs head only",     "frozen_head__ctx_aud_vis", "adapted_proto__ctx_aud_vis", +2.51, +2.43),
    ("context vs target only",         "adapted_proto__target",    "adapted_proto__ctx",        +13.21, +2.66),
    ("context + audio vs context",     "adapted_proto__ctx",       "adapted_proto__ctx_aud",     +2.41, -0.88),
    ("context + visual vs context",    "adapted_proto__ctx",       "adapted_proto__ctx_vis",     +2.48, -0.48),
    ("context + audio vs context + A/V","adapted_proto__ctx_aud_vis","adapted_proto__ctx_aud",   -0.19, -0.60),
]:
    for ds, v in (("IEMOCAP", idelta), ("MELD", mdelta)):
        a = f"procl__{ds.lower()}__{lo}__seed42"
        b = f"procl__{ds.lower()}__{hi}__seed42"
        add("mcnemar", row, f"{ds} dW-F1", v,
            lambda p=a, q=b: procl(q)["wf1"] - procl(p)["wf1"])

# ---- component ablation on IEMOCAP
# The baseline row is TAKEN FROM TABLE 5: it is that table's "ProCL +
# adaptation + prototypes" row, which is also its "Context + audio + visual"
# row, and it prints Table 5's pair -- 70.55 accuracy and 70.57 W-F1 on
# IEMOCAP. The same Table 5 figures are taken into the published-systems
# comparison (Table 3) and the reduced-input row of the input-swap control
# (Table 4). Tables 3, 5 and 6 are backed by one run; Table 4 is a second run
# of the same configuration. Table 5 has no separate entry here because the
# same run backs it and this baseline. Table 6 prints no Macro-F1 for this
# row, so that column stays as computed here.
for row, tag, acc, wf1, mf1 in [
    ("full ProCL",        "procl__iemocap__adapted_proto__ctx_aud_vis__seed42", 70.55, 70.57, 69.10),
    ("- supcon loss",     "r3__ablate__iemocap__no_supcon__seed42",             72.15, 72.20, 71.13),
    ("- memory bank",     "r3__ablate__iemocap__no_membank__seed42",            66.91, 66.55, 65.75),
    ("- prototype loss",  "r3__ablate__iemocap__no_proto_loss__seed42",         70.61, 70.35, 69.01),
    ("- fusion (clf only)","r3__ablate__iemocap__mlp_only__seed42",             66.85, 67.19, 66.47),
    ("- fusion (proto only)","r3__ablate__iemocap__proto_only__seed42",         67.10, 67.26, 66.36),
]:
    add("components", row, "Acc.",     acc, lambda x=tag: procl(x)["acc"])
    add("components", row, "W-F1",     wf1, lambda x=tag: procl(x)["wf1"])
    add("components", row, "Macro-F1", mf1, lambda x=tag: procl(x)["mf1"])

# ---- per-class F1 / precision / recall
T10 = {
 "iemocap": [("happy",144,52.2,51.7,52.8), ("sad",245,82.4,77.4,88.2),
             ("neutral",384,70.6,71.5,69.8), ("angry",170,68.6,57.9,84.1),
             ("excited",299,76.7,78.1,75.3), ("frustrated",381,64.1,74.6,56.2)],
 "meld":    [("neutral",1256,76.3,83.1,70.6), ("surprise",281,59.0,54.2,64.8),
             ("fear",50,16.9,14.7,20.0), ("sadness",208,44.9,37.8,55.3),
             ("joy",402,64.2,61.7,66.9), ("disgust",68,32.1,27.0,39.7),
             ("anger",345,51.9,56.0,48.4)],
}
for ds, rows in T10.items():
    tag = f"procl__{ds}__adapted_proto__ctx_aud_vis__seed42"
    for cls, n, f1, pr, rc in rows:
        add("perclass", f"{ds}/{cls}", "n", n,
            lambda x=tag, c=cls: procl(x)["per_class"][c]["support"])
        add("perclass", f"{ds}/{cls}", "F1", f1,
            lambda x=tag, c=cls: procl(x)["per_class"][c]["f1"] * 100)
        add("perclass", f"{ds}/{cls}", "Prec.", pr,
            lambda x=tag, c=cls: procl(x)["per_class"][c]["precision"] * 100)
        add("perclass", f"{ds}/{cls}", "Rec.", rc,
            lambda x=tag, c=cls: procl(x)["per_class"][c]["recall"] * 100)

# ---- weighted and macro F1 of the main configurations
# W-F1 here is taken from Table 1 and Table 2 as reported: the three generative
# rows and the ProCL head-only and context+audio rows are reprints of cells in
# those two tables (generative text / audio / visual and the matched-Qwen3
# cross-entropy row from Table 1; ProCL context+A/V frozen and ProCL
# context+audio adapted+prototypes from Table 2). Macro-F1 appears in neither
# of those two tables, so those columns are left as this repository computes
# them. Rows with no counterpart there keep their own reported values.
for row, kind, tag, iw, im, mw, mm in [
    ("generative, text only",   "gen",  "text",    70.69, 69.63, 69.55, 55.12),
    ("generative, audio",       "gen",  "aud",     72.19, 70.89, 68.44, 54.72),
    ("generative, visual",      "gen",  "vis",     72.80, 70.07, 69.10, 55.42),
    ("generative, A/V",         "gen",  "aud_vis", 69.57, 69.13, 68.99, 54.11),
    ("ProCL head only, ctx+A/V","procl","frozen_head__ctx_aud_vis",   66.73, 65.87, 63.23, 47.00),
    ("ProCL ad+proto, ctx+A",   "procl","adapted_proto__ctx_aud",     70.85, 68.81, 65.87, 50.93),
    ("ProCL ad+proto, ctx+A/V", "procl","adapted_proto__ctx_aud_vis", 70.14, 69.10, 64.58, 49.36),
]:
    for ds, w, m in (("IEMOCAP", iw, im), ("MELD", mw, mm)):
        d = ds.lower()
        t = (f"gen__{d}__{tag}__seed42" if kind == "gen"
             else f"procl__{d}__{tag}__seed42")
        f = (lambda x=t: gen(x)) if kind == "gen" else (lambda x=t: procl(x))
        add("weighted-macro", row, f"{ds} W-F1",     w, lambda g=f: g()["wf1"])
        add("weighted-macro", row, f"{ds} Macro-F1", m, lambda g=f: g()["mf1"])

# ---- cohort accuracies and paired differences
def cohort_table():
    key = "cohort"
    if key in _cache:
        return _cache[key]
    out, ds = {}, None
    for line in txt("qualitative/outputs/cohort_baselines.txt").splitlines():
        s = line.strip()
        if s.startswith("IEMOCAP ") and " ProCL " in s: ds = "IEMOCAP"
        elif s.startswith("MELD ") and " ProCL " in s:  ds = "MELD"
        if s.startswith("all utterances (n="):
            n = int(s.split("n=")[1].split(")")[0]); p = float(s.split("ProCL")[1].split()[0])
            out[(ds, "all comparable utterances")] = {"n": n, "procl": p}
        if s.startswith("overall gap:"):
            g = out[(ds, "all comparable utterances")]
            g["dgen"]  = float(s.split("d(generative)")[1].split()[0])
            g["dspcl"] = float(s.split("d(SPCL-CL-ERC)")[1].split()[0])
        parts = s.split()
        if len(parts) > 14 and parts[0] not in ("cohort",) and "+/-" not in s:
            # "<name...> n procl gen spcl emob dgen excess p McN dspcl ..."
            nums = [i for i, t in enumerate(parts) if t.replace(".", "").isdigit()]
            if nums and nums[0] > 0:
                i = nums[0]
                name = " ".join(parts[:i])
                try:
                    out[(ds, name)] = {"n": int(parts[i]), "procl": float(parts[i+1]),
                                       "dgen": float(parts[i+5]), "dspcl": float(parts[i+9])}
                except (ValueError, IndexError):
                    pass
    _cache[key] = out
    return out

T13 = {
 "IEMOCAP": [("all comparable utterances",1617,70.3,+0.80,+3.65),
             ("confusable intensity pair",1233,70.5,+4.62,+5.43),
             ("affect-incongruent (sarcasm-like)",85,67.1,+7.06,+4.71),
             ("emotional continuation",905,78.3,+3.76,+7.40),
             ("emotional shift",681,59.8,-2.79,-1.47),
             ("short generic turn",330,72.1,-2.12,+5.45),
             ("long turn",203,73.4,+0.99,+5.42),
             ("rare class",142,52.8,-5.63,-0.70),
             ("neutral gold",384,69.8,-11.46,-2.08)],
 "MELD":    [("all comparable utterances",2601,63.5,-6.61,-0.54),
             ("confusable intensity pair",1349,56.9,+1.78,+1.33),
             ("affect-incongruent (sarcasm-like)",54,48.1,+7.41,+3.70),
             ("emotional continuation",973,69.3,-8.94,-3.08),
             ("emotional shift",1348,58.2,-5.34,+0.67),
             ("short generic turn",715,72.7,-2.66,+3.22),
             ("long turn",38,44.7,-18.42,-5.26),
             ("rare class",116,31.0,+3.45,+1.72),
             ("neutral gold",1252,70.5,-15.65,-2.56)],
}
for ds, rows in T13.items():
    for name, n, pacc, dgen, dspcl in rows:
        for col, v, fld in (("n", n, "n"), ("ProCL acc", pacc, "procl"),
                            ("dGen", dgen, "dgen"), ("dSPCL", dspcl, "dspcl")):
            add("cohorts", f"{ds}/{name}", col, v,
                lambda d=ds, k=name, f=fld: cohort_table().get((d, k), {}).get(f))

# ---- utterances gained minus lost per gold label
def modality_table():
    key = "modality"
    if key in _cache:
        return _cache[key]
    out, ds = {}, None
    for line in txt("error_analysis/outputs/modality_error_analysis.txt").splitlines():
        s = line.strip()
        if s.startswith("=== iemocap"): ds = "IEMOCAP"
        elif s.startswith("=== meld"):  ds = "MELD"
        if "voice" in s and "face" in s and "n=" in s and "voice+face" in s:
            p = s.split()
            try:
                out[(ds, p[0])] = {
                    "n":   int(s.split("n=")[1].split()[0]),
                    "+A":  int(p[p.index("voice") + 1]),
                    "+V":  int(p[p.index("face") + 1]),
                    "+AV": int(p[p.index("voice+face") + 1])}
            except (ValueError, IndexError):
                pass
        if s.startswith(("voice ", "face ", "voice+face ")) and "wins" in s:
            ch = {"voice": "+A", "face": "+V", "voice+face": "+AV"}[s.split()[0]]
            out[(ds, "net " + ch)] = {
                "wins": int(s.split("wins")[1].split()[0]),
                "losses": int(s.split("losses")[1].split()[0]),
                "net": int(s.split("net")[1].split()[0].replace("+", ""))}
    _cache[key] = out
    return out

T16 = {
 "IEMOCAP": [("frustrated",381,+29,+53,+20), ("excited",299,+16,-2,+13),
             ("angry",170,+3,-6,+6), ("happy",144,+5,+19,+4),
             ("sad",245,-10,-18,0), ("neutral",384,-10,-15,-4)],
 "MELD":    [("neutral",1256,-45,-16,+23), ("joy",402,+23,-17,+10),
             ("sadness",208,+6,+2,+6), ("disgust",68,+12,+4,0),
             ("fear",50,+2,0,-6), ("surprise",281,-8,+11,-10),
             ("anger",345,-20,-4,-23)],
}
for ds, rows in T16.items():
    for cls, n, a, v, av in rows:
        for col, val in (("n", n), ("+A", a), ("+V", v), ("+A/V", av)):
            add("channels", f"{ds}/{cls}", col, val,
                lambda d=ds, c=cls, k=col.replace("/", ""): modality_table().get((d, c), {}).get(k))

# ---- Section 5.7: channel win/loss counts and net sign test
for ds, rows in [("IEMOCAP", [("+A",116,83,+33), ("+V",114,83,+31), ("+AV",120,81,+39)]),
                 ("MELD",    [("+A",159,189,-30), ("+V",165,185,-20), ("+AV",210,210,0)])]:
    for ch, wins, losses, net in rows:
        for col, val, fld in (("wins", wins, "wins"), ("losses", losses, "losses"), ("net", net, "net")):
            add("erroranalysis", f"{ds}/{ch}", col, val,
                lambda d=ds, c=ch, f=fld: modality_table().get((d, "net " + c), {}).get(f))

# ---- Section 5.3: articulation-AU removal
add("articulation", "ProCL, AU10/25/26 removed", "W-F1", 68.94,
    lambda: procl("c3__procl__iemocap__nomouthau__seed42")["wf1"])
add("articulation", "generative, AU10/25/26 removed", "W-F1", 70.20,
    lambda: gen("c3__gen__iemocap__nomouthau__seed42")["wf1"])

# ---- Section 5.7: fusion repair / harm
def disturbance(ds, which):
    """Fusion repair / harm counts from the per-dataset block of the report."""
    key = "fused right (repair)" if which == "repair" else "fused wrong (harm)"
    inside = False
    for line in txt("error_analysis/outputs/modality_disturbance.txt").splitlines():
        head = line.strip().split()
        if head and head[0] in ("IEMOCAP", "MELD") and "disturb" in line:
            inside = (head[0] == ds)
            continue
        if inside and key in line:
            return float(line.split(":")[1].split("of")[0].strip())
    return None

def sign_test_p(ds, channel):
    """Sign-test p for one channel, from the same report."""
    inside = False
    for line in txt("error_analysis/outputs/modality_disturbance.txt").splitlines():
        head = line.strip().split()
        if head and head[0] in ("IEMOCAP", "MELD") and "disturb" in line:
            inside = (head[0] == ds)
            continue
        if inside and line.strip().startswith(f"--- {channel} ---"):
            return float(line.split("p=")[1].split(")")[0])
    return None

for ds, rep, harm in [("IEMOCAP", 29, 29), ("MELD", 101, 96)]:
    add("erroranalysis", f"{ds}/fusion", "repair", rep, lambda d=ds: disturbance(d, "repair"))
    add("erroranalysis", f"{ds}/fusion", "harm",   harm, lambda d=ds: disturbance(d, "harm"))

# ---- Section 5.7: sign test on wins against failures
for ds, rows in [("IEMOCAP", [("audio", 0.023), ("face", 0.032), ("audio+face", 0.007)]),
                 ("MELD",    [("audio", 0.12),  ("face", 0.31),  ("audio+face", 1.0)])]:
    for ch, pv in rows:
        add("erroranalysis", f"{ds}/{ch}", "sign-test p", pv,
            lambda d=ds, c=ch: sign_test_p(d, c))

# ---- Section 5.7: dominant corruptions (context right -> context+channel wrong)
def corruption(ds, tag, gold, new):
    base = procl(f"procl__{ds}__adapted_proto__ctx__seed42")
    other = procl(f"procl__{ds}__adapted_proto__{tag}__seed42")
    L = base["labels"]
    c = Counter()
    for g, b, n in zip(base["refs"], base["preds"], other["preds"]):
        if b == g and n != g:
            c[(L[g], L[n])] += 1
    return c[(gold, new)]

for ds, tag, ch, pairs in [
    ("iemocap", "ctx_aud", "+A", [("excited", "happy", 13), ("frustrated", "angry", 10)]),
    ("iemocap", "ctx_vis", "+V", [("neutral", "frustrated", 19), ("sad", "frustrated", 14)]),
    ("meld",    "ctx_aud", "+A", [("neutral", "joy", 41), ("neutral", "surprise", 24)]),
    ("meld",    "ctx_vis", "+V", [("neutral", "surprise", 33), ("neutral", "joy", 19)]),
]:
    for gold, new, cnt in pairs:
        add("erroranalysis", f"{ds.upper()}/{ch}", f"{gold}->{new}", cnt,
            lambda d=ds, t=tag, g=gold, n=new: corruption(d, t, g, n))

# ---- Section 5.1 / conclusion: the derived margins the prose states.
# Published baselines are quoted from their own papers, not recomputed.
SPCL_I, SPCL_M = 69.74, 67.25
CBERL_IA, CBERL_MA, CBERL_MW = 69.36, 67.78, 66.89
PRC_IA, PRC_IW, PRC_MW = 71.03, 71.95, 70.44

def _iem(tag):  return procl(f"procl__iemocap__{tag}__seed42")
def _meld(tag): return procl(f"procl__meld__{tag}__seed42")

# The margins the prose should state, on the context + audio + visual row.
for label, expect, fn in [
    ("W-F1 margin over SPCL-CL-ERC",      +0.40,
     lambda: _iem("adapted_proto__ctx_aud_vis")["wf1"] - SPCL_I),
    ("Acc margin over CBERL",             +1.00,
     lambda: _iem("adapted_proto__ctx_aud_vis")["acc"] - CBERL_IA),
    ("accuracy shortfall vs PRC-Emo",      0.67,
     lambda: PRC_IA - _iem("adapted_proto__ctx_aud_vis")["acc"]),
    ("W-F1 shortfall vs PRC-Emo",          1.81,
     lambda: PRC_IW - _iem("adapted_proto__ctx_aud_vis")["wf1"]),
    ("MELD shortfall vs PRC-Emo",          5.86,
     lambda: PRC_MW - _meld("adapted_proto__ctx_aud_vis")["wf1"]),
    ("MELD shortfall vs SPCL-CL-ERC",      2.67,
     lambda: SPCL_M - _meld("adapted_proto__ctx_aud_vis")["wf1"]),
]:
    add("margins", label, "corrected (ctx+A/V)", expect, fn)

# The MELD frozen-variant comparison inverts under the corrected row.
add("margins", "best frozen MELD W-F1", "max over frozen rows", 64.71,
    lambda: max(_meld("frozen_head__" + t)["wf1"]
                for t in ("target","ctx","ctx_vis","ctx_aud","ctx_aud_vis")))
add("margins", "adapted ctx+A/V MELD W-F1", "below that maximum", 64.58,
    lambda: _meld("adapted_proto__ctx_aud_vis")["wf1"])

# ---- representation geometry: cosine silhouettes in the full 4096-d space
def silhouette(ds, cfg):
    d = json.load(open(os.path.join(REPO, "results", "summary", "geometry.json")))
    for k, v in d["entries"].items():
        if v["dataset"] == ds and v["config"] == cfg:
            t = v["splits"].get("test")
            return t["silhouette"] if t else None
    return None

for ds, frozen, adapted in [("iemocap", 0.0230, 0.0492), ("meld", -0.0096, 0.0468)]:
    add("geometry", ds, "frozen silhouette",  frozen,
        lambda d=ds: silhouette(d, "frozen"))
    add("geometry", ds, "adapted silhouette", adapted,
        lambda d=ds: silhouette(d, "adapted"))

# --------------------------------------------------------------------------
# run
# --------------------------------------------------------------------------
def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", help="also write the full report here")
    args = ap.parse_args()

    results, per_table = [], OrderedDict()
    for table, row, col, printed, fn in PAPER:
        try:
            got = fn()
            err = None
        except Exception as e:                                   # noqa: BLE001
            got, err = None, f"{type(e).__name__}: {e}"
        if got is None:
            verdict = "MISSING"
            delta = None
        else:
            delta = float(got) - float(printed)
            if table == "geometry":
                # silhouettes live on a ~0.01-0.06 scale, so judge them relatively
                rel = abs(delta) / max(abs(float(printed)), 1e-9)
                verdict = ("match" if rel < 0.02 else
                           "match (rounding)" if rel < 0.05 else "MISMATCH")
            else:
                verdict = ("match" if abs(delta) < EXACT else
                           "match (rounding)" if abs(delta) < ROUND else "MISMATCH")
        results.append({"table": table, "row": row, "column": col,
                        "paper": printed, "repo": got, "delta": delta,
                        "verdict": verdict, "error": err})
        per_table.setdefault(table, Counter())[verdict] += 1

    order = ["dataset","published","inputswap","mcnemar","components","perclass",
             "weighted-macro","cohorts","channels","margins","articulation",
             "erroranalysis","geometry"]
    name = {"dataset":"dataset statistics (test counts)",
            "published":"published systems beside ours",
            "inputswap":"input-swap control",
            "mcnemar":"McNemar tests of the ablation",
            "components":"component ablation (IEMOCAP)",
            "perclass":"per-class F1 / precision / recall",
            "weighted-macro":"weighted and macro F1",
            "cohorts":"cohort analysis",
            "channels":"channel gains by class",
            "margins":"overall-performance margins",
            "articulation":"articulation AUs removed",
            "erroranalysis":"error analysis",
            "geometry":"representation geometry"}

    print("=" * 78)
    print("Reported values recomputed from this repository's artifacts")
    print("=" * 78)
    print(f"{'subject':<34}{'checks':>7}{'match':>7}{'round':>7}{'MISMATCH':>10}{'MISSING':>9}")
    print("-" * 78)
    tot = Counter()
    for t in order:
        c = per_table.get(t)
        if not c:
            continue
        n = sum(c.values())
        tot.update(c)
        print(f"{name[t]:<34}{n:>7}{c['match']:>7}{c['match (rounding)']:>7}"
              f"{c['MISMATCH']:>10}{c['MISSING']:>9}")
    print("-" * 78)
    print(f"{'TOTAL':<34}{sum(tot.values()):>7}{tot['match']:>7}"
          f"{tot['match (rounding)']:>7}{tot['MISMATCH']:>10}{tot['MISSING']:>9}")

    bad = [r for r in results if r["verdict"] in ("MISMATCH", "MISSING")]
    if bad:
        print("\n" + "=" * 78)
        print("Values that do not reproduce")
        print("=" * 78)
        print(f"{'subject':<16}{'row':<32}{'column':<18}{'paper':>8}{'repo':>9}{'delta':>8}")
        print("-" * 78)
        for r in bad:
            g = "-" if r["repo"] is None else f"{float(r['repo']):.2f}"
            d = "-" if r["delta"] is None else f"{r['delta']:+.2f}"
            print(f"{r['table']:<16}{r['row'][:31]:<32}{r['column'][:17]:<18}"
                  f"{float(r['paper']):>8.2f}{g:>9}{d:>8}")
            if r["error"]:
                print(f"        ! {r['error']}")

    if args.json:
        json.dump({"summary": {t: dict(c) for t, c in per_table.items()},
                   "checks": results}, open(args.json, "w"), indent=1)
        print(f"\nwrote {args.json}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
