# Result tables, recomputed on one seed

The published-systems rows, the input-swap control, the McNemar tests, the
component ablation, the per-class metrics, the weighted / macro F1 table and the
MELD dialogue table — same rows and same column layout as reported, with our
numbers replaced by their seed-42 values. Tables are keyed by subject, not by
any write-up's numbering.

> The generative ERC results, the ProCL-versus-discriminative comparison and the
> two-axis ablation over learning components and inputs are not built here.
> The repository ships the generative pipeline for them under `generative-pipeline/` and no
> numbers of its own. See `PROVENANCE.md`.


```sh
cd <repo root>
P=${PROCL_PYTHON:-python}      # an interpreter with numpy, scipy, scikit-learn
$P -I paper_tables/tables_data.py            # -> outputs/paper_tables_seed42.json
$P -I paper_tables/make_paper_tables_pdf.py  # -> outputs/ProCL_Paper_Tables_Seed42.pdf
```

| File | Contents |
|---|---|
| `tables_data.py` | Computes every table. Published rows are constants copied from their own papers and marked as such; our rows are read from `results/procl/` and `checkpoints_gen/`. |
| `make_paper_tables_pdf.py` | Renders them into one PDF. |
| `outputs/paper_tables_seed42.json` | The same numbers as data, for pasting into LaTeX. |
| `outputs/ProCL_Paper_Tables_Seed42.pdf` | The document (3 pages). Built on demand — rendered PDFs are not committed. |

## What differs from the reported tables, structurally

* **Every cell is one number.** All results are on seed 42, so each cell is that
  run's own value.
* **The McNemar table is a single p-value** and a plain p<0.05 verdict, since
  there is one run per configuration. It is labelled as such in the PDF.
* **Published rows are shaded** (DAG-ERC, EmoBERTa, SACL-LSTM, CBERL, SPCL-CL-ERC,
  MSE-Adapter, CoG-BART, InstructERC, BiosERC, PRC-Emo, MMGCN, MultiDAG+CL,
  DER-GCN, GraphSmile, BERT-ERC). They have no seed; nothing about them was
  recomputed. The published-systems table additionally carries *our
  reproductions* of SPCL-CL-ERC and EmoBERTa as a footnote — clearly separated, because the shaded published figures
  remain the ones to cite.

## Validation

**The MELD dialogue table reproduces exactly** — all five utterances, all four
conditions, the same "Correct" column and the same AU intensities. It is already
a seed-42 table as reported, so this is a direct check that this pipeline
computes what was reported.

## Two cautions before copying numbers across

1. **The component ablation's `− supervised contrastive loss` row.** At seed 42
   removing SupCon *improves* W-F1 to 72.20, i.e. +2.06 over full ProCL. It is a
   single run, so do not present it as evidence that the loss is unnecessary.
2. **The input-swap control.** Seed-42 ProCL beats the generative pipeline on the
   IEMOCAP reduced input by 70.45 vs 67.31 (+3.14).

Single-seed tables show what one run says, not how reliable it is. All results
here are on seed 42.
