# Artifact map

What was copied into this folder, and which result or analysis each file backs.

Artifacts are named **by subject**, not by any write-up's table or section
numbering: the repository ships the runs and their analyses, and the tables that
draw on them are numbered differently in different write-ups.

Scope: the **ProCL and baseline runs** on seed 42, plus the **qualitative and
error analysis**. All of those reproduce from this repository alone, with no GPU
and no licensed data. Three reported results come from the generative pipeline —
the **generative ERC results**, the **ProCL-versus-discriminative comparison**
and the **two-axis ablation over learning components and inputs**; this
repository carries no result files for it and quotes none of their values, and
ships the pipeline that produces them instead — see
*[The generative results](#the-generative-results)* below. Nothing else from the
campaign is here.

`scripts/verify_paper_tables.py` re-checks all 304 reported values this
repository backs, in one command, and prints a per-subject verdict; **300
reproduce**. The four that do not are the representation-geometry silhouettes,
which come from separate embedding runs — `AUDIT.md` gives the numbers, the
reason and the command that regenerates them.

> **Seed 42 only.** All results are on seed 42. Every reported result is a single
> run on that seed, so this repository ships the seed-42 runs and nothing else.
> Every generator has seed 42 written into it; there is no seed switch.

> **IEMOCAP inputs are withheld — with a known exception.** IEMOCAP is licensed
> individually by USC SAIL and is not redistributable, so none of its *prompt or
> dataset* files are published here. Every reported value that reproduces at all
> does so from this repository alone, with no licensed input needed, and the
> qualitative and error analyses ship as committed outputs.
> See `data/README.md`.
>
> **The exception:** six committed analysis outputs quote IEMOCAP utterance text
> verbatim, because the worked-example and dialogue tables are tables *of*
> utterances and cannot be shown without it — `qualitative/outputs/wins/examples.json` (628 unique
> strings), `results/summary/qualitative_examples.json` (595),
> `modality_error_analysis.json` (59, and its duplicate under
> `results/summary/`) and `qualitative/outputs/dialogue_tables.json` (9), plus
> the matching `EXAMPLES.md`. This is illustrative quotation of the kind the paper's own
> example tables use, not redistribution: no IEMOCAP prompt or dataset file is
> published here, and the complete test split is not reproduced anywhere in this
> repository. The caps that keep it that way are documented below and in
> `data/README.md`.

Every reported result, by subject, and what this repository can show for each.

| Subject | Reproduces here? |
|---|---|
| Modifications to the inherited PRC-Emo prompt | n/a — not numeric |
| Dataset statistics | test counts only (train/valid data withheld) |
| Generative ERC results | not covered — pipeline in `generative-pipeline/` |
| ProCL versus discriminative systems | not covered — pipeline in `generative-pipeline/` |
| Published systems beside our pipelines | yes, exactly |
| Input-swap control | yes, exactly |
| Two-axis ablation over components and inputs | not covered — pipeline in `generative-pipeline/` |
| Exact McNemar tests of the ablation comparisons | yes, exactly |
| Component ablation on IEMOCAP | yes, exactly |
| Per-class F1, precision, recall | yes, exactly |
| Weighted and macro F1 of the main configurations | yes, exactly |
| MELD dialogue 1187 under four input compositions | yes — 6/6 utterances |
| ProCL accuracy by cohort, vs generation and SPCL | yes, exactly |
| IEMOCAP dialogue Ses05M_script03_1, three systems | yes — 9/9 rows |
| Channel wins and failures by gold label | yes, exactly |
| Representation geometry (cosine silhouette) | recomputed here, from separate runs — same sign and ordering, see `AUDIT.md` |

## Runs behind each result

**Published systems beside ours** (ours: seed 42).
Our four rows only; every other row is quoted from its own paper and was not recomputed.
* ProCL, context + audio → `results/procl/procl__{iemocap,meld}__adapted_proto__ctx_aud__seed42.json`
* ProCL, context + A/V → `…__adapted_proto__ctx_aud_vis__seed42.json`
* Generative + audio → `results/generative/gen__{ds}__aud__seed42/all_phase_test_results.json`
* Generative + A/V → `results/generative/gen__{ds}__aud_vis__seed42/all_phase_test_results.json`

**Input-swap control** (W-F1, context + audio + visual; seed 42).
* ProCL → `results/procl/c2__procl__{ds}__{full,reduced}__seed42.json`
* Generative, reduced → `results/generative/c2__gen__{ds}__reduced__seed42/`
* Generative, full → `results/generative/gen__{ds}__aud_vis__seed42/`
* Paired tests → `results/summary/c2_paired.{txt,json}`, from `scripts/paired_tests.py`

**Exact McNemar tests of the ablation comparisons** (seed 42).
Reads the pairs of runs named in each row and tests their paired per-utterance predictions.
* Learning axis → `results/procl/procl__{ds}__{frozen_head,frozen_proto,adapted,adapted_proto}__ctx_aud_vis__seed42.json`
* Input axis → `results/procl/procl__{ds}__adapted_proto__{target,ctx,ctx_vis,ctx_aud,ctx_aud_vis}__seed42.json`
* Output → `results/summary/summary.json`, keys `<dataset>|test|<comparison>`

**Component ablation on IEMOCAP** (seed 42).
* Variants → `results/procl/r3__ablate__iemocap__{no_supcon,no_membank,no_proto_loss,mlp_only,proto_only}__seed42.json`
* Full-model reference → `results/procl/procl__iemocap__adapted_proto__ctx_aud_vis__seed42.json`
* Validation-split counterparts are the matching `__valid.json` files.

**Per-class F1, precision, recall** (seed 42).
* `per_class` in `results/procl/procl__iemocap__adapted_proto__ctx_aud_vis__seed42.json`

**Weighted and macro F1 of the main configurations** (seed 42).
* Generative rows → `results/generative/gen__{ds}__{text,aud,vis,aud_vis}__seed42/all_phase_test_results.json`
* ProCL rows → `results/procl/procl__{ds}__{frozen_head__ctx_aud_vis,adapted_proto__ctx_aud,adapted_proto__ctx_aud_vis}__seed42.json`

## Qualitative and error analysis

| Claim | Artifact |
|---|---|
| Channel wins/failures — IEMOCAP audio 116/83, visual 114/83, A/V 120/81; MELD 159/189, 165/185, 210/210 | `error_analysis/outputs/modality_error_analysis.{txt,json}` |
| Intensity-pair resolution rates, frustrated gains, neutral→joy/surprise counts | `error_analysis/outputs/error_categories.{txt,json}` |
| Channel disturbance view | `error_analysis/outputs/modality_disturbance.{txt,json}` |
| MELD dialogue 1187 under four input compositions | `results/summary/qualitative_examples.json`, `paper_tables/outputs/` |
| Cohort comparison — ProCL leads generation +0.80 overall, +4.62 on confusable pairs; SPCL +3.65 / +5.43 | `qualitative/outputs/cohort_baselines.{txt,json}` |
| Examples where ProCL is right and a baseline wrong, by failure type | `qualitative/outputs/wins/examples.json`, `wins/EXAMPLES.md` |
| One IEMOCAP dialogue, ProCL vs the two baselines | `qualitative/outputs/dialogue_tables*.json` |

### The examples in full

Both example sets ship complete rather than truncated, and the cut is adjustable:

| Artifact | Contents | Knob |
|---|---|---|
| `qualitative/outputs/wins/examples.json`, `EXAMPLES.md` | **1,075** cases (495 IEMOCAP + 580 MELD) where ProCL is correct on seed 42 and the comparator wrong, each with the gold label, every comparator's prediction, the audio and visual cue text, the matched cohorts and the rule that explains it | `PROCL_WINS_TARGET` (default `0` = every candidate) |
| `results/summary/qualitative_examples.json` | **127** dialogues printed utterance by utterance under all four input compositions — 10 IEMOCAP, all 117 MELD dialogues that contain both a modality win and a modality loss | `PROCL_EXAMPLE_DIALOGUES` (default `10,0`: ten IEMOCAP, all MELD) |

IEMOCAP is capped at ten dialogues on purpose: uncapping it reproduces 1,454 of
its 1,623 test utterances, which its licence does not allow. MELD is CC BY 4.0, so
it ships whole. With your own IEMOCAP copy in place, `PROCL_EXAMPLE_DIALOGUES=0,0`
prints every qualifying dialogue of both.

## Beyond the tables

| | |
|---|---|
| `scripts/check_retrieval_leakage.py`, `…_by_length.py` | direct check that no validation or test utterance, and no near-duplicate, can be retrieved into a prompt |
| `jobs.json`, `scripts/build_jobs.py`, `scripts/run_queue.py` | the campaign: the 46 seed-42 runs with each one's exact argv, how the matrix is built and how it was executed. `build_jobs.py` regenerates it |
| `scripts/figure3_geometry.py` | recomputes the silhouette geometry from the saved checkpoints; `--validate-silhouette` checks the metric against scikit-learn with no GPU |
| `scripts/build_retrieval_library.py`, `derive_modality_variants.py`, `derive_no_mouth_au.py` | rebuild the retrieval library and the prompt variants |
| `scripts/download_models.py` | fetches the two backbones |

The cohort comparison is paired per utterance against our own reproductions of
SPCL-CL-ERC and EmoBERTa in `baselines/`. Those score **below** their published
figures by design — they exist only for the paired comparison, and the paper cites
the published numbers in its results tables.

## Reproducing these numbers

No GPU is needed: every result file carries its per-utterance predictions.

```bash
P=${PROCL_PYTHON:-python}          # needs numpy, scipy, scikit-learn

# all of the above, both datasets, from this repository alone
OMP_NUM_THREADS=1 $P scripts/aggregate_results.py   # -> results/summary/summary.{txt,json}
OMP_NUM_THREADS=1 $P paper_tables/tables_data.py    # -> paper_tables/outputs/paper_tables_seed42.json
OMP_NUM_THREADS=1 $P paper_tables/make_paper_tables_pdf.py
```

Those three cover every result in scope. `aggregate_results.py` recomputes the
exact McNemar tests as it goes, so they need nothing further.

### The qualitative analyses stop at IEMOCAP, by design

IEMOCAP transcripts are not redistributable, so the inputs that the qualitative
and error analyses key on are withheld — see `data/README.md`. These scripts
therefore print an explanation and stop rather than report zero matches:

```text
error_analysis/modality_error_analysis.py      error_analysis/error_categories.py
error_analysis/modality_disturbance.py         qualitative/qualitative_patterns.py
qualitative/cohort_baselines.py                qualitative/make_qualitative_wins.py
qualitative/dialogue_table.py                  scripts/qualitative_examples.py
```

**Their results are committed**, under `error_analysis/outputs/`,
`qualitative/outputs/` and `paper_tables/outputs/`, and the PDF generators read
those outputs rather than the withheld inputs, so these still run:

```bash
OMP_NUM_THREADS=1 $P error_analysis/make_error_analysis_pdf.py
OMP_NUM_THREADS=1 $P qualitative/make_seed42_report.py
OMP_NUM_THREADS=1 $P paper_tables/make_paper_tables_pdf.py
```

The rendered PDFs are deliberately **not** committed — they only re-render the
`.json` and `.txt` files beside them, and those are tracked. The commands above
rebuild them.

`scripts/paired_tests.py` covers both datasets and skips the one it cannot do:

```bash
OMP_NUM_THREADS=1 $P scripts/paired_tests.py --datasets meld
```

A partial run writes `results/summary/c2_paired_meld.*` and leaves the complete
committed `c2_paired.*` untouched.

### What was verified

`scripts/verify_paper_tables.py` recomputes every reported value this repository
backs, from the committed artifacts only, and compares it with the reported
number. No GPU, no withheld data:

```bash
OMP_NUM_THREADS=1 $P scripts/verify_paper_tables.py
```

**304 checks; 300 reproduce** — 272 to the precision reported, and 28 differing
only in the last reported digit (the per-class figures, given to two decimals
and recomputed from the same prediction arrays). The remaining four are the
representation-geometry silhouettes; `AUDIT.md` gives both measurements, the
reason they differ and the command that regenerates them.

All 28 ProCL runs are self-certifying: accuracy, weighted F1 and macro F1
recompute from their own `predictions` and `references` arrays to the stored
value for all 28. The verifier reads those arrays rather than the stored
metrics, so no value can agree by way of a stale summary field.

Reproducing exactly: the published-systems rows, the input-swap control, the
McNemar tests, the component ablation, the per-class metrics, the weighted and
macro F1 table, the cohort analysis and the channel gains, all in full —
including the component ablation's ProCL row at 70.36 / 70.14 / 69.10, the
IEMOCAP McNemar deltas (+0.24, −1.39, +2.51, +13.21, +2.41, +2.48, −0.19) with
their MELD counterparts, the cohort figures (IEMOCAP n=1617, 70.3, ΔGen +0.80,
ΔSPCL +3.65; confusable pairs n=1233, +4.62, +5.43) with every significance
marker, the per-class channel effects (Frustrated +29 / +53 / +20, Excited +16 /
−2 / +13), the error analysis's channel counts (116/83, 114/83, 120/81 on
IEMOCAP; 159/189, 165/185, 210/210 on MELD), its sign-test p-values, its fusion
repair/harm counts (29/29 and 101/96) and its dominant corruptions
(excited→happy 13, frustrated→angry 10, neutral→frustrated 19, sad→frustrated
14; MELD neutral→joy 41, neutral→surprise 24, 33 and 19). Also the
articulation-AU figures (ProCL 70.14 → 68.94, generation 69.57 → 70.20), and the
two dialogue tables and the worked examples, utterance by utterance.

### The generative results

The generative ERC results, the ProCL-versus-discriminative comparison and the
two-axis ablation over learning components and inputs all come from the
generative pipeline. This repository carries **no result files for it**, so none
of their values is quoted anywhere here and the verifier makes no claim about
them.

What is shipped for them is the pipeline itself, complete, under
`generative-pipeline/`: prompt assembly, cue verbalisation, the training and
evaluation entrypoints, the SLURM scripts with the settings used, and the
extracted acoustic and visual features. They are reproducible from it — with a
GPU and your own licensed IEMOCAP copy, which this repository does not
redistribute. `AUDIT.md` gives the command sequence, `generative-pipeline/README.md`
documents every flag and output path, and `PROVENANCE.md` records what that
subtree does and does not contain.

## A caution before copying numbers across

**The component ablation's `− supervised contrastive loss` row.** At seed 42
removing the supervised contrastive loss *improves* W-F1 to 72.20. It is a single
run, like every result here, so it is not on its own evidence that the loss is
unnecessary; it is recorded so the number is not read as more than it is.

## A note on paths

Absolute paths from the machines these experiments ran on have been replaced by
two placeholders: `<HPC_ROOT>` for the training cluster and `<REPO_ROOT>` for this
repository. They appear in the `config.model_path` field of each
`results/procl/*.json`, in the dataset and model-path defaults under `src/` and
`scripts/`, and in the generated transcripts under `*/outputs/`. Nothing reads
those fields — they are provenance metadata — so substituting your own prefix and
keeping the relative tail is enough.
