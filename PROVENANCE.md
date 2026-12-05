# Where each result's data comes from

This repository is assembled from two sources, one per group of results. The
groups are named by subject rather than by any write-up's table numbering,
because the tables that draw on them are numbered differently in different
write-ups.

## The ProCL and baseline results — seed 42, results included

**All results are on seed 42.** Every result in this group is a single run on
that seed, so the seed-42 runs are what is cited and what is shipped.

Result files carry per-utterance `predictions` and `references`, so every
reported value recomputes without a GPU and without any licensed data:

    python scripts/verify_paper_tables.py

**304 checks, 300 reproduce, nothing missing.** 272 match to the precision
reported and 28 differ only in the last reported digit. The remaining four are
the representation-geometry silhouettes: they came from separate embedding runs, and `AUDIT.md`
prints both measurements, shows that sign, ordering and direction agree in all
four cells, and gives the script that regenerates the geometry from the saved
checkpoints.

The only edit made to the result files is that `config.model_path` was rewritten
to `<HPC_ROOT>/...`; `metrics`, `predictions` and `references` are untouched and
byte-identical to the campaign output.

## The generative results — the pipeline, in `generative-pipeline/`

The generative ERC results, the ProCL-versus-discriminative comparison and the
two-axis ablation over learning components and inputs all come from the
generative pipeline. `generative-pipeline/` is that pipeline, shipped complete: prompt assembly, cue verbalisation, the training and
evaluation entrypoints, the SLURM scripts with the settings used, and the
extracted acoustic and visual features.

**It contains no result files**, so this repository carries **no values of its own
for those three results**. They are excluded from the verification script, from
`AUDIT.md` and from `paper_tables/`, and no number from them is quoted anywhere
here. What is provided is the pipeline that produces them, so they can be re-run
against your own copy of the data — `AUDIT.md` gives the command sequence and
`generative-pipeline/README.md` documents every flag and output path.

Re-running them needs a GPU and IEMOCAP, which USC SAIL licenses individually and
which is not redistributable. `generative-pipeline/download_job.sh` takes your
own credential from the environment.

## Four changes made to the pipeline copy

1. **A credential was removed.** `generative-pipeline/download_job.sh` had a USC
   SAIL IEMOCAP username and password written into it. It now reads
   `$IEMOCAP_USER` and `$IEMOCAP_PASSWORD` from the environment. Use the
   credential issued to you.
2. **Absolute paths were made generic.** One cluster path ran throughout; it is
   now `<HPC_ROOT>`, and an OpenSSL prefix is `<OPENSSL_PREFIX>`. Set both to
   suit your own machine. The directory layout below each root is unchanged.
3. **The IEMOCAP prompt and dataset files were removed**, for the same licensing
   reason that keeps them out of the top-level `data/`: `data/iemocap.*` quoted
   IEMOCAP transcripts verbatim. The verbalised OpenSMILE and OpenFace
   descriptors, which carry no transcript, are kept. `data/README.md` documents
   how to rebuild the rest from your own licensed copy.
4. **The directory was renamed** to `generative-pipeline/`.

Code, filenames, comments and the MELD data are otherwise unmodified.

## Overlap between the two

73 of `generative-pipeline/`'s files also exist at the top level of this
repository, 71 of them byte-identical: both trees descend from the same PRC-Emo
codebase, so the shared prompt-construction and cue-extraction modules appear in
each. The two that differ are `README.md` and `download_job.sh`. Nothing reads
across the boundary — each tree runs from its own copy.
