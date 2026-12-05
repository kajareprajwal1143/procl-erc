# Error analysis

**All results are on seed 42.**

Everything for the error analysis of ProCL: the rule-based error categories, the
per-channel modality analysis, and the study of where adding audio or
facial cues *disturbs* a prediction that context alone got right. Generators and
their outputs live together here.

Python: any interpreter with numpy, scipy and scikit-learn. Run every script
with `-I` and from the repository root, not from inside this folder —
each resolves its own `ROOT`, and `-I` stops the interpreter importing anything
out of the working directory.

## What is here

| File | What it does |
|---|---|
| `modality_disturbance.py` | **The disturbance study.** For each channel addition (ctx→ctx+A, ctx+V, ctx+A/V): win/loss/net counts with a sign test, the rows the channel breaks, what is in the descriptor on those rows measured against its own corpus base rate, and whether fusing both channels repairs or compounds single-channel damage. |
| `error_categories.py` | Tags each error of the headline configuration with overlapping rule-based categories (withheld facial evidence, misleading audio, context copying across a shift, valence flip, …), each with a strict counterfactual variant. |
| `modality_error_analysis.py` | Seed-42 per-channel analysis behind the reported error analysis: wins and failures per channel, arousal direction, articulation-AU confound, prosody terms, per-class net effect. |
| `make_error_analysis_pdf.py` | Builds the error-analysis addendum PDF from `outputs/modality_error_analysis.json`. Blue marks material new relative to the submitted paper. |
| `helpers/` | Symlinks to shared modules that stay in `../scripts/` because other generators import them too. Edit `../scripts/`, not these links. |
| `outputs/` | Everything the scripts above produce. |

## Outputs

| File | Contents |
|---|---|
| `outputs/modality_disturbance.txt` / `.json` | The disturbance study on seed 42. The `.txt` is the console transcript. |
| `outputs/error_categories.txt` / `.json` | Error-category shares with their strict counterfactual variants. |
| `outputs/modality_error_analysis.txt` / `.json` | Per-channel seed-42 statistics and the worked dialogues. |
| `outputs/Qualitative_Error_Analysis.pdf` | The analysis PDF. Built on demand — rendered PDFs are not committed. |

## Regenerating

```sh
cd <repo root>
P=${PROCL_PYTHON:-python}      # an interpreter with numpy, scipy, scikit-learn
$P -I error_analysis/modality_disturbance.py                  # seed 42, the default
$P -I error_analysis/error_categories.py
$P -I error_analysis/modality_error_analysis.py               # feeds the PDF
$P -I error_analysis/make_error_analysis_pdf.py
```

**All results are on seed 42**, written into each script; there is no seed
switch, and every generator writes the untagged filenames.

## The findings

**Seed 42 reproduces the reported error analysis exactly** — IEMOCAP audio 116/83,
MELD audio net −30, MELD audio-visual 210/210. That is a useful check that this
pipeline computes what the paper reported.

**On IEMOCAP every channel has a positive net effect on this seed**, by the sign
test on wins against losses: audio 116/83 (+33, p=0.0231), face 114/83 (+31,
p=0.0323), audio+face 120/81 (+39, p=0.0072). These are single-run counts, so
they say what seed 42 does, not how reliable the effect is.

**What causes the damage,** on rows where context is right on seed 42 and
context+channel wrong on it — all figures from
`outputs/modality_disturbance.txt`:

* **Audio does not escalate arousal more than the text already does** — 56.1% of
  audio's directional errors overshoot, against a 55.1% base rate for the context
  run's own errors. The control matters; without it the figure would look damning.
  Face is 55.0% and audio+face 51.9%, both at or below that base rate.
* **Quiet delivery is the signature.** `low energy` appears on 39.8% of
  audio-broken rows (+6.7 pts over its corpus share) and 39.5% of audio+face
  breakages (+6.5 pts). The channel misreads low-energy speech rather than
  over-exciting it.
* **The mouth-AU confound is exonerated here.** An articulation unit (jaw drop,
  lips part, chin raiser) tops the visual block on 57.8% of face-broken rows and
  49.4% of audio+face rows, against a **58.7% corpus base rate** — at or below
  chance. It does not explain the visual failures.
* **Corruptions stay inside intensity pairs** (`happy→excited`, `excited→neutral`,
  `frustrated→angry`): 70–81% of broken rows are confusable intensity pairs, the
  same cohort ProCL *wins* on. The channels help and hurt in the same place.
* **Fusion reshuffles rather than repairs.** It fixes 29 of the 369 rows where
  both single channels failed and breaks 29 of the 1,016 where both succeeded —
  a net of exactly zero. Fusion neither reliably repairs nor reliably breaks a
  case; it changes which ones it gets.

## Paths kept alive

These files moved here from `scripts/`, `qualitative/` and `results/summary/`.
Every old path is now a symlink to its new home, so earlier commands and
references still resolve:

```
scripts/error_categories.py                   -> error_analysis/error_categories.py
scripts/modality_error_analysis.py            -> error_analysis/modality_error_analysis.py
qualitative/modality_disturbance.py           -> error_analysis/modality_disturbance.py
qualitative/make_qualitative_pdf.py           -> error_analysis/make_error_analysis_pdf.py
results/summary/error_categories.json         -> error_analysis/outputs/...
results/summary/modality_error_analysis.json  -> error_analysis/outputs/...
qualitative/outputs/modality_disturbance*     -> error_analysis/outputs/...
```

`qualitative/make_qualitative_wins.py` was repointed at the new locations and
still builds. (Two paper-update generators that also read these outputs are not
distributed here.) The shared loaders (`qualitative_examples.py`,
`align_predictions.py`) stayed in `../scripts/` because the qualitative and paper
generators import them as well.
