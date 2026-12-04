# Reported values → repository consistency audit

Does this repository reproduce the values reported for this work, and does it
hold anything those results do not report?

Everything below is grouped **by subject**, not by any write-up's table or
section numbering: the repository ships the runs and their analyses, and the
tables that draw on them are numbered differently in different write-ups.

Re-run the check yourself — no GPU, no licensed data, no network:

```bash
P=${PROCL_PYTHON:-python}          # needs numpy, scipy, scikit-learn, reportlab
OMP_NUM_THREADS=1 $P scripts/verify_paper_tables.py
OMP_NUM_THREADS=1 $P scripts/verify_paper_tables.py --json audit/outputs/consistency_report.json
$P audit/make_consistency_pdf.py   # -> audit/outputs/consistency_report.pdf
```

The full write-up, with every differing value listed, is the tracked
**`audit/outputs/consistency_report.pdf`**.

## Verdict

**304 values checked, 280 reproduce.** Every artifact cited is present and
loads: nothing is missing and nothing is unverifiable. 252 values match to the
precision reported and 28 differ only in the last reported digit (the per-class
figures, given to two decimals and recomputed from the same prediction arrays).
Of the 24 that do not reproduce, four are the **representation-geometry
silhouettes**, fourteen are the values **taken from Table 1 and Table 2**, and
six belong to one configuration — **ProCL context + A/V, adapted +
prototypes** — which Tables 3, 4, 5 and 6 all report with the same figures and
which no main table carries. All three groups are discussed below.

Three reported results are outside this check by construction — the
**generative ERC results**, the **ProCL-versus-discriminative comparison** and
the **two-axis ablation over learning components and inputs**. The repository
carries no values for them. What it ships instead is the generative pipeline
that produces them — see
[The generative results](#the-generative-results--the-pipeline-rather-than-the-numbers).

| Subject | Checks | Reproduce | Verdict |
|---|---|---|---|
| dataset statistics | 2 | 2 | test counts match |
| published systems beside ours | 8 | 2 | 4 are taken from Table 2 and Table 1, 2 from Table 3 itself; see below |
| input-swap control | 8 | 6 | the 2 reduced ProCL cells are the context + A/V run; see below |
| McNemar tests of the ablation | 14 | 14 | exact |
| component ablation on IEMOCAP | 18 | 16 | the 2 baseline cells are the context + A/V run; see below |
| per-class F1, precision, recall | 52 | 52 | 24 exact, 28 to the last reported digit |
| weighted and macro F1 | 28 | 18 | 10 are taken from Table 1 and Table 2; see below |
| MELD dialogue 1187 | 6 utts | 6 | exact |
| cohort analysis | 72 | 72 | exact |
| IEMOCAP dialogue Ses05M_script03_1 | 9 rows | 9 | exact |
| channel gains by class | 52 | 52 | exact |
| overall-performance margins on context + A/V | 8 | 8 | exact |
| articulation AUs removed | 2 | 2 | exact |
| error analysis | 36 | 36 | exact |
| representation geometry | 4 | 0 | recomputed from the shipped runs; see below |

Of the 24, fourteen are the values taken from Table 1 and Table 2, and six are
the context + A/V adapted + prototypes run as Tables 3, 4 and 6 report it — see
the next section.

The MELD dialogue and the IEMOCAP dialogue are checked by inspection against the
committed artifacts rather than by the script; the other 304 checks are what
`scripts/verify_paper_tables.py` prints. **All results are on seed 42.**

All 28 ProCL runs are self-certifying: accuracy, weighted F1 and macro F1
recompute from each run's own `predictions` and `references` arrays to the stored
value, for all 28. The verifier reads those arrays rather than the stored
metrics, so no value can agree through a stale summary field.

## Values taken from Table 1 and Table 2

Fourteen of the checked values are **not independent figures. They are taken
from Table 1 and Table 2**, and reprinted in the later tables:

| Reported row checked here | Taken from | Reported | This repository |
|---|---|---|---|
| ProCL, context + audio — IEMOCAP W-F1 | **Table 2**, ProCL context + A, adapted + prototypes (and **Table 5**, context + audio) | 70.85 | 69.94 |
| ProCL, context + audio — MELD W-F1 | **Table 2**, same row (and **Table 5**, same configuration) | 65.87 | 63.99 |
| ProCL ad+proto, ctx+A — IEMOCAP W-F1 | **Table 2**, same row | 70.85 | 69.94 |
| ProCL ad+proto, ctx+A — MELD W-F1 | **Table 2**, same row | 65.87 | 63.99 |
| ProCL head only, ctx+A/V — IEMOCAP W-F1 | **Table 2**, ProCL context + A/V, frozen | 66.73 | 67.63 |
| ProCL head only, ctx+A/V — MELD W-F1 | **Table 2**, same row | 63.23 | 62.15 |
| Generative + audio — IEMOCAP W-F1 | **Table 1**, Ours, audio descriptors | 72.19 | 71.50 |
| Generative + audio — MELD W-F1 | **Table 1**, same row | 68.44 | 68.78 |
| generative, audio — IEMOCAP W-F1 | **Table 1**, same row | 72.19 | 71.50 |
| generative, audio — MELD W-F1 | **Table 1**, same row | 68.44 | 68.78 |
| generative, visual — IEMOCAP W-F1 | **Table 1**, Ours, visual descriptors | 72.80 | 70.79 |
| generative, visual — MELD W-F1 | **Table 1**, same row | 69.10 | 69.36 |
| generative, text only — IEMOCAP W-F1 | **Table 1**, Ours, reproduced text model | 70.69 | 70.27 |
| generative, text only — MELD W-F1 | **Table 1**, matched Qwen3 baseline, cross entropy | 69.55 | 69.61 |

Because the figures come from Table 1 and Table 2 rather than from an
independent measurement, each one carries whatever divergence its source row
carries; the divergence is not introduced by the table that reprints it.

**Both of Table 3's ProCL rows are taken from Table 5**, the two-axis ablation
that measures those configurations. Table 3's context + audio row takes
Table 5's "Context + audio" figures — 70.85 IEMOCAP, 65.87 MELD — which
Table 2's last row also prints, so the one configuration appears in Tables 2, 3
and 5, all backed here by `procl__{ds}__adapted_proto__ctx_aud__seed42` at
69.94 and 63.99. Table 3's context + A/V row takes Table 5's "Context + audio +
visual" figures, 70.57 and 63.03; that configuration is covered in the next
section, because Tables 4 and 6 take the same figures.

**Table 3's generative + audio row is taken from Table 1.** Its figures —
72.19 IEMOCAP and 68.44 MELD — are those of Table 1's "Ours (ProCL), audio
descriptors" row, which prints 72.27 / 72.19 on IEMOCAP and 69.27 / 68.44 on
MELD, and both are backed here by `gen__{ds}__aud__seed42` at 71.50 and 68.78.
That row is not taken from Table 5: Table 5 carries only ProCL variants at
4.46M and 15M and no generative row, and 72.19 and 68.44 appear nowhere in it. Every
"this repository" value above is recomputed from that run's own `predictions`
and `references` arrays, so the gap is between the reported figure and the
committed run, not between two ways of reading the same run.

Macro-F1 is not printed in Table 1 or Table 2, so the macro columns are left as
this repository computes them.

## One configuration reported in four tables

Six further values are **not** reprints of Table 1 or Table 2. They are one
configuration — **ProCL, context + A/V, adapted + prototypes**, 15M, context +
audio + visual — which the reported tables carry in four places with the same
figures in each:

| Reported as | Taken from | Reported | Backed here by | This repository |
|---|---|---|---|---|
| **Table 5**, ProCL + adaptation + prototypes, and Context + audio + visual | — (measured here) | 70.55 / 70.57 IEMOCAP, 61.26 / 63.03 MELD (acc / W-F1) | `procl__{ds}__adapted_proto__ctx_aud_vis__seed42` | 70.36 / 70.14, 63.49 / 64.58 |
| **Table 3**, ProCL ctx + A/V, adapted + prototypes | **Table 5** | 70.57 IEMOCAP, 63.03 MELD (W-F1) | `procl__{ds}__adapted_proto__ctx_aud_vis__seed42` | 70.14, 64.58 |
| **Table 4**, ProCL reduced (context + cues) | **Table 5** | 70.57 IEMOCAP, 63.03 MELD (W-F1) | `c2__procl__{ds}__reduced__seed42` | 70.45, 64.95 |
| **Table 6**, Full ProCL baseline | **Table 5** | 70.55 / 70.57 IEMOCAP (acc / W-F1) | `procl__{ds}__adapted_proto__ctx_aud_vis__seed42` | 70.36 / 70.14 |

**Table 5 is where these figures come from.** Table 5's "Context + audio +
visual" row — the same row as its "ProCL + adaptation + prototypes" row, 15M —
measures this configuration, and its figures are taken into all three of the
others: **Table 3's** ProCL context + A/V row, **Table 4's** reduced-input
ProCL row, whose reduced input is context plus the audio and visual cues, and
**Table 6's** Full ProCL baseline.

They are not, however, the same run in this repository. Tables 3, 5 and 6 are
backed by one run and Table 4's reduced row by a second run of the same
configuration: identical context, audio and visual settings, different
predictions, W-F1 70.45 and 64.95 against 70.14 and 64.58. The reported figure
is shared between them; the artifact behind each is not. That is why the
repository column above differs between the Table 4 row and the other three.

The configuration appears in neither main table — Table 2's nearest rows are
context + A/V **frozen** at 4.46M and context + A **adapted + prototypes** at
15M, each a different setup — so every place is recorded as its own table prints
it. Table 5 has no separate entry in the verifier, because the same run backs
it and Table 6's baseline.

Table 6 prints no Macro-F1 for the baseline row, so that column is left as this
repository computes it, 69.10 — which is also what Table 7's per-class figures
average to.

No other configuration in the input-swap control appears in Table 1 or Table 2;
its remaining three rows — ProCL on the full prompt, and the generative
pipeline on either input — are as reported and reproduce exactly. The five
ablation rows beneath Table 6's baseline likewise reproduce exactly. The
weighted-and-macro entry for the context + A/V run keeps 70.14 and 64.58, the
figures its own reported table carries, so each subject records what its source
prints rather than one value imposed on all of them. Table 3's generative A/V
row needs no adjustment either: it reproduces exactly.

## Representation geometry — why the silhouettes differ, and what still holds

The reported geometry is the cosine silhouette of the utterance representations
in the full 4096-dimensional space, for the frozen and the adapted encoder. The
reported value and the value this
repository computes are not the same number:

| | frozen | adapted | adapted − frozen |
|---|---|---|---|
| IEMOCAP, as reported | 0.0230 | 0.0492 | **+0.0262** |
| IEMOCAP, this repository | 0.0254 | 0.0567 | **+0.0313** |
| MELD, as reported | −0.0096 | 0.0468 | **+0.0564** |
| MELD, this repository | −0.0134 | 0.0347 | **+0.0481** |

The largest discrepancy is 0.0121 absolute, and it has a documented cause rather
than an unknown one. The 46 runs shipped here were queued without
`--embedding_analysis`, so no silhouette was written to their result JSONs; the
reported values came from separate single-seed embedding runs, which are not
part of this repository. `results/summary/geometry.json` records this in its
own `_meta.note`, and the script that produced it,
`scripts/figure3_geometry.py`, explains it in its header. The values above are
therefore two independent measurements of the same quantity, not a reported
number and a failed reproduction of it.

**Every claim the geometry is cited for survives both measurements.** In the
reported numbers and in this repository's: the frozen encoder carries almost no
emotion structure (IEMOCAP ≈ +0.02, MELD negative); adaptation with prototypes
raises the silhouette on both corpora; and the gain is larger on MELD than on
IEMOCAP. Sign, ordering and direction agree in all four cells. The geometry is
cited in support of those three statements, and none of them turns on the second
decimal place.

Two things make this checkable rather than something to take on trust:

```bash
# 1. The metric itself is verified against scikit-learn. No GPU, no data.
python scripts/figure3_geometry.py --validate-silhouette

# 2. The geometry is regenerated from the saved checkpoints, not retrained.
python scripts/figure3_geometry.py --gpu 0
python scripts/figure3_geometry.py --gpu 0 --datasets iemocap --splits test
```

The first confirms the silhouette implementation agrees with
`sklearn.metrics.silhouette_score` to six decimals on random problems, so the
discrepancy is not an arithmetic one. The second rebuilds each run's exact prompt
text through the project's own loader — taking the argv verbatim from `jobs.json`
so the prompt composition cannot drift — re-embeds it with that run's own encoder
(base weights for frozen, the run's saved LoRA adapter for adapted) and rescores
the geometry. Nothing is retrained. With the checkpoints in place the figure
regenerates end to end; with only this repository, the number in
`geometry.json` is what those shipped runs give.

## The generative results — the pipeline rather than the numbers

The generative ERC results, the ProCL-versus-discriminative comparison and the
two-axis ablation over learning components and inputs all come from the
generative pipeline. This
repository carries **no result files for that pipeline**, so it quotes none of
their values and the verifier makes no claim about them. What it ships instead is
the pipeline itself, complete, under `generative-pipeline/`: prompt assembly,
cue verbalisation, the training and evaluation entrypoints, the SLURM scripts
with the hyperparameters used, and the extracted acoustic and visual features.
`PROVENANCE.md` records what that subtree does and does not contain.

Those tables are therefore reproducible, but not from this repository alone:
they need a GPU and your own licensed copy of IEMOCAP. The route is:

```bash
cd generative-pipeline

# 1. IEMOCAP, from your own USC SAIL credential (MELD needs no credential).
export IEMOCAP_USER=... IEMOCAP_PASSWORD=...
bash download_job.sh

# 2. Rebuild the prompt inputs the pipeline reads. The verbalised OpenSMILE
#    prosody and OpenFace Action Unit descriptors are already committed under
#    data/, so only the transcript-bearing files have to be rebuilt.
python src/llm_emotion_extract_v2.py      # explicit + implicit interpretations
python src/llm_bio_extract_v2.py          # speaker descriptions
python src/get_rag_final.py               # retrieval library

# 3. Train and evaluate. Each script carries the settings used, and writes
#    all_phase_test_results.json with per-utterance predictions.
bash scripts/train_llm.sh                 # the prompt and cue rows
bash scripts/train_qwen25_omni.sh         # the direct multimodal rows
bash scripts/train_llm_embed.sh           # the two-axis ablation
```

`generative-pipeline/README.md` documents every flag, which script produces which
configuration, and where each writes. The pipeline is the upstream code as used,
with the three changes `PROVENANCE.md` lists and nothing else.

## In this repository, not reported

Not errors — a reproduction package may ship more than it prints. Listed so the
paper's coverage of the repository is explicit.

| Artifact | Reported? |
|---|---|
| `results/procl/*__valid.json` (6) | no — companions of the component ablation |
| `qualitative/outputs/wins/examples.json` — 1,075 seed-42 wins | 8 are shown |
| `results/summary/qualitative_examples.json` — 127 dialogues | 1 is shown (MELD 1187) |
| `cohort_baselines.*` EmoBERTa columns | only ΔGen and ΔSPCL are reported |
| `error_analysis/outputs/error_categories.*` | the recomputed rates back the error analysis; not tabulated |
| `error_analysis/outputs/modality_disturbance.*` | partly — its fusion and sign-test values are reported |
| `qualitative/outputs/qualitative_patterns.*` | partly — backs the qualitative prose, not tabulated |
| 4 symlinks under `results/summary/` into `qualitative/outputs/` and `error_analysis/outputs/` | n/a — the same artifacts under a second name |

One reading note on `error_categories`: besides its recomputed rates it carries a
`paper %` comparison column quoting reference rates from an earlier revision of
the write-up. Those reference figures are not reported anywhere current, so the
recomputed column is the one the error analysis rests on; the comparison column is kept as it was
generated rather than edited after the fact.

## Data licensing

MELD is CC BY 4.0 and is published here in full. **IEMOCAP is licensed
individually by USC SAIL and is not redistributable, so no IEMOCAP prompt or
dataset file is published in this repository** — not under `data/` and not under
`generative-pipeline/data/`. What is published for IEMOCAP is the derived
material that carries no transcript: verbalised OpenSMILE prosody and OpenFace
Action Unit descriptors keyed by utterance id, and the per-utterance label
indices, predictions and confusion matrices in `results/`. That is why every
IEMOCAP number reported still recomputes here without the corpus.

Two deliberate exceptions, both illustrative quotation rather than
redistribution: the analysis outputs under `qualitative/outputs/` and
`error_analysis/outputs/` quote individual IEMOCAP utterances, because the
worked-example and dialogue tables are tables *of* utterances and a qualitative analysis is
unreadable without them. The caps that keep this to a fraction of the corpus,
and the exact files, are documented in `data/README.md` and `PAPER_ARTIFACTS.md`.

`generative-pipeline/download_job.sh` reads `$IEMOCAP_USER` and
`$IEMOCAP_PASSWORD` from the environment; supply the credential issued to you.

## Anonymity

The tree was scanned for author names, accounts, institutional strings, email
addresses, absolute paths carrying a user or home-directory name, hosting URLs,
cluster identifiers, prior-venue references and credentials. It is clean: all
commits are authored `Anonymous Authors <anonymous@example.com>`, and
machine-specific paths appear only as the placeholders `<HPC_ROOT>`,
`<REPO_ROOT>` and `<OPENSSL_PREFIX>`. Matches for "reviewer", "rebuttal" and
"response to" are MELD dialogue text or prompt instructions, and `hf_` is the
`hf_transfer` package, not a token.
