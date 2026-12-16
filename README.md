# Misconceptor: Diagnosing Specific Recursion and Big-O Misconceptions in Open-Ended CS Exam Answers

**Team Members:** Michael Kao

**Course:** CMPE 258 — Deep Learning, Fall 2026 (Dr. Kaikai Liu)

**Selected Track:** Option 2 — LLMs + AI Agent System (Evaluation-First)

## Status (2026-12-01): all six conditions scored

- **Labels.** All 63 answers on the evaluation sheet are labeled by one
  rater. The labels are frozen in `annotation/gold_provisional.csv` and stay
  provisional until a second rater has labeled a subset.
- **Built.** All six ablation conditions, the retrieval corpus, the Critic
  and its positive control, with 155 passing unit tests.
- **Scored.** All six conditions, on all 63 answers, with the local model
  `gpt-oss:20b`:

| Condition | Macro-F1 | 95% bootstrap interval | Accuracy |
|---|---|---|---|
| 0 keyword baseline | 0.451 | 0.312 to 0.564 | 0.587 |
| 1 direct LLM | 0.388 | 0.256 to 0.534 | 0.651 |
| 2 + retrieval | 0.604 | 0.418 to 0.757 | 0.698 |
| 3 + taxonomy and few-shot | 0.757 | 0.592 to 0.883 | 0.794 |
| 4 + Critic loop | 0.763 | 0.599 to 0.891 | 0.810 |
| 4b self-consistency control | 0.812 | 0.648 to 0.914 | 0.857 |

- **The mechanism claim.** With the revised Critic prompt (`critic_v2`) the
  Critic asked for more material on 14 of 62 answers and changed one label.
  Condition 4 minus condition 3 is +0.006 macro-F1 (interval 0.000 to 0.021)
  at 2.1 times the tokens per answer. The self-consistency control scored
  higher than condition 4 (4 minus 4b: -0.049, interval -0.134 to +0.009).
  The Critic did not pass its positive control
  ([docs/CRITIC_SPEC.md](docs/CRITIC_SPEC.md), section 9), so this is a result
  about this Critic prompt on this model.
- **Report.** [docs/report/misconceptor_report.pdf](docs/report/misconceptor_report.pdf). The working tables behind it are in [docs/REPORT_DRAFT.md](docs/REPORT_DRAFT.md), section 10.

## Abstract

Automated grading tells an instructor *whether* an open-ended answer is
correct, but rarely *which* misconception produced the error. Misconceptor
classifies student answers about **recursion** and **Big-O / algorithmic
complexity analysis** into a specific misconception id from a taxonomy built
from published CS misconception literature (11 of its 28 items are still
provisional), or into `none`, `other_error` or `insufficient_evidence`. The
project tests one mechanism claim:
**critic-driven, insufficiency-triggered re-retrieval improves
specific-misconception classification beyond a single-pass prompt that already
includes the taxonomy and few-shot examples.** We test this against an ablation
ladder: a keyword baseline, a direct LLM, course-material RAG, single-pass
taxonomy grounding, the critic loop, and a self-consistency baseline matched on
token budget, so a win from extra compute is not mistaken for a win from the
mechanism. Evaluation uses a small labeled set: 63 answers to seven questions
from the Mohler ASAG dataset, labeled by one rater. (The dataset first
proposed, JorGPT, turned out to have no recursion or Big-O questions.) Neither
dataset carries misconception labels. We report macro-F1 with bootstrap
confidence intervals and paired comparisons.

**Result: the claim is not supported on this data.** The single-pass taxonomy
prompt reaches a macro-F1 of 0.757. The critic loop reaches 0.763 (difference
+0.006, 95% interval 0.000 to 0.021) at 2.1 times the tokens per answer, the
self-consistency baseline reaches 0.812, and the Critic failed the positive
control written for it. Most of the gain over a direct LLM (0.388) comes from
what is put into the prompt once: course material, then the taxonomy with
examples. The planned second rater, the human rating of whether cited evidence
supports each diagnosis, and the paraphrase check were not done; the report
lists these as limitations.

## Documents

- [docs/report/misconceptor_report.pdf](docs/report/misconceptor_report.pdf): the final report (IEEE conference format); LaTeX source beside it, built with `tectonic misconceptor_report.tex`
- [docs/PROJECT_PROPOSAL.md](docs/PROJECT_PROPOSAL.md): proposal, with changes after feedback, metrics, data facts and the timeline checklist
- [docs/RESEARCH_PLAN.md](docs/RESEARCH_PLAN.md): internal research plan (mechanism, baselines, controls)
- [docs/LITERATURE_SURVEY.md](docs/LITERATURE_SURVEY.md): literature survey (five areas), with a Verification line per entry
- [docs/REVIEW_2026-10-18.md](docs/REVIEW_2026-10-18.md): project review (inventory, verified sources, gaps, order of work)
- [docs/CRITIC_SPEC.md](docs/CRITIC_SPEC.md): specification of the Critic, condition 4, its control 4b and the positive control
- [docs/REPORT_DRAFT.md](docs/REPORT_DRAFT.md): draft of the final report; section 10 holds the provisional result tables
- [docs/AI_NOVELTY_AUDIT.md](docs/AI_NOVELTY_AUDIT.md): novelty & feasibility audit, with post-feedback addendum
- [annotation/README.md](annotation/README.md) and [annotation/schema.md](annotation/schema.md): human annotation workflow and labeling rules (schema v0.3)

## Reproducing the paper's results

Every number in the final report comes from a run folder committed under
`results/`. Each folder holds the predictions, a manifest with the settings
and file hashes, and the scores. No model is needed to regenerate the tables.

| Paper | Run folder under `results/` | Where the numbers are |
|---|---|---|
| Table II, Fig. 2: condition 0 | `0_keyword_20261122-042257` | `metrics.json` (`scores`), `manifest.json` (tokens and calls per row) |
| Table II, Fig. 2: condition 1 | `1_gpt-oss-20b_20261122-042535` | same |
| Table II, Fig. 2: condition 2 | `2_gpt-oss-20b_20261122-044046` | same |
| Table II, Fig. 2: condition 3 | `3_gpt-oss-20b_20261122-045620` | same |
| Table II, Fig. 2: condition 4 | `4_gpt-oss-20b_20261201-182939` | same |
| Table II, Fig. 2: condition 4b | `4b_gpt-oss-20b_20261201-190556` | same |
| Table III: paired comparisons | the six folders above | `evaluate.py --compare`, see below |
| Table IV: per-class F1 | the six folders above | `metrics.json` (`scores.per_class`) |
| Table V: positive control | `pc_gpt-oss-20b_20261201-175648` (`critic_v1`), `pc_gpt-oss-20b_20261201-182357` (`critic_v2`) | `summary.md` |
| Table VI: `devstral`, conditions 1, 2, 3 | `1_devstral_20261215-182339`, `2_devstral_20261215-185641`, `3_devstral_20261215-173543` | `metrics.json`, `manifest.json` (tokens, `wall_seconds`) |
| Table VI: `deepseek-r1:14b`, conditions 1, 2, 3 | `1_deepseek-r1-14b_20261215-183120`, `2_deepseek-r1-14b_20261215-191335`, `3_deepseek-r1-14b_20261215-175506` | same |

To recompute a row of Table III, for example condition 4 minus condition 3:

```bash
python scripts/evaluate.py --run 4_gpt-oss-20b_20261201-182939 --gold annotation/gold_provisional.csv --compare 3_gpt-oss-20b_20261122-045620
```

The difference, its interval and the McNemar counts are written to the
`comparison` field of that run's `metrics.json`. To run a condition again from
scratch, see Setup below.

## Repository Structure

```
docs/                   # proposal, research plan, literature survey, project review, report draft, novelty audit
data/
  raw/                  # gitignored, never committed (see Data):
                        #   dataset_en.csv, dataset_es.csv      JorGPT
                        #   mohler/cleaned-oe-00001.parquet     Mohler ASAG
  processed/            # scope_report.md (tracked); derived CSV/JSONL/parquet (gitignored)
  corpus/               # retrieval corpus for conditions 2 to 4b: course notes and instructor answers, 102 chunks
taxonomy/
  recursion_bigO.yaml   # the label definitions: 28 items + 3 special labels (version 0.2)
annotation/
  README.md             # human annotation workflow
  schema.md             # labeling rules (v0.3)
  pilot_sheet.csv       # the 63-row eval sheet, kept unlabeled; every condition reads it
  my_pass.csv           # first rater's working copy, all 63 rows labeled
  gold_provisional.csv  # frozen copy of those labels, used for scoring (one rater, provisional)
  gold_provisional.json # what the frozen file is and when it was frozen
  session_log.md        # one line per labeling session
  pilot_identity.json   # frozen SHA-256 fingerprints of the sheet's source cells
  progress.json         # initial progress snapshot (0 of 63 labeled)
configs/
  models.yaml           # base model, providers, generation settings (no keys)
  datasets.yaml         # where the raw datasets live, for the pilot scripts
  scope_keywords.yaml   # keyword filter used in the feasibility pilot
  prompts/              # versioned prompt templates for conditions 1 to 4b and the Critic
  controls/             # authored cases for the Critic's positive control
src/
  config.py             # paths, YAML loading, API-key and model resolution
  llm.py                # OpenAI-compatible chat client with an on-disk response cache
  schema.py             # prediction record, closed label set, validators, citation check
  retrieval.py          # BM25 retrieval over data/corpus/
  baselines/            # conditions 0, 1, 2, 3 and 4b
  pipeline/             # condition 4: the Critic, the re-retrieval loop, the positive control
  eval/metrics.py       # macro-F1, bootstrap CI, paired bootstrap, McNemar, coverage, kappa
scripts/
  inspect_jorgpt.py     # feasibility pilot: schema and samples of data/raw/
  filter_scope.py       # feasibility pilot: flag in-scope questions
  build_pilot_sheet.py  # rebuild annotation/pilot_sheet.csv from the Mohler parquet
  validate_taxonomy.py  # check the taxonomy file
  annotation_sheet.py   # validate human labels and report progress
  annotate.py           # label the sheet by hand in the terminal (writes a working copy only)
  build_corpus.py       # chunk data/corpus/ into chunks.jsonl
  run_condition.py      # run one condition (0, 1, 2, 3, 4 or 4b) -> results/<run_id>/
  run_positive_control.py  # run the Critic's positive control
  evaluate.py           # score a run -> metrics.json, metrics.md
tests/                  # unit tests: schema, LLM cache, metrics, retrieval, all six conditions, positive control, annotation tools
results/
  <run_id>/             # one folder per run; run_id = <cond>_<model>_<YYYYMMDD-HHMMSS>
    manifest.json       #   condition, model, prompt hash, settings, git commit, tokens, cost
    predictions.jsonl   #   one validated record per answer
    errors.jsonl        #   answers whose model output failed validation
    metrics.json        #   written by scripts/evaluate.py
    metrics.md          #   the same report, readable
  cache/                # LLM response cache (gitignored)
notebooks/              # exploration only
Makefile                # shortcuts for the commands below; `make help` lists them
requirements.txt
.env.example            # template for API-key variables; not needed for the local default model
```

Committed run folders: one full run for each of the six conditions, and the
runs of the Critic's positive control.

## Data

`data/raw/` is gitignored and holds two datasets. Neither is needed to run
any condition or the evaluation, which read the tracked sheet
`annotation/pilot_sheet.csv`. The raw files are needed only to re-run the
feasibility pilot (`scripts/inspect_jorgpt.py`, `scripts/filter_scope.py`) or
to rebuild the sheet (`scripts/build_pilot_sheet.py`).

| Dataset | Local path | Source | Used for |
|---|---|---|---|
| Mohler ASAG (Mohler, Bunescu & Mihalcea 2011) | `data/raw/mohler/cleaned-oe-00001.parquet` | Hugging Face dataset `nkazi/MohlerASAG`, `cleaned/open_ended`, license CC-BY-4.0 | The eval set: 63 of its 2,273 answers, from 7 of its 81 questions |
| JorGPT | `data/raw/dataset_en.csv`, `data/raw/dataset_es.csv` | *Data* 2026, 11(3), 59, doi:10.3390/data11030059 | Feasibility pilot only: 0 of its 50 questions are in scope |

The Mohler `cleaned` split is Penn-Treebank tokenized, and its grading scale
differs by exam; see the Data section of the proposal before using it.

To download the raw files again (run from the repository root):

```bash
mkdir -p data/raw/mohler
curl -L -o data/raw/mohler/cleaned-oe-00001.parquet https://huggingface.co/datasets/nkazi/MohlerASAG/resolve/main/data/cleaned-oe-00001.parquet
curl -L -o data/raw/dataset_en.csv "https://zenodo.org/records/18981627/files/dataset_en.csv?download=1"
curl -L -o data/raw/dataset_es.csv "https://zenodo.org/records/18981627/files/dataset_es.csv?download=1"
```

JorGPT is on Zenodo (version 3, doi:10.5281/zenodo.18981627; the article cites
doi:10.5281/zenodo.18369061, which resolves to the same record), license
CC-BY-4.0. The files used in this project have these checksums:

| File | Checksum |
|---|---|
| `cleaned-oe-00001.parquet` | SHA-256 `f2aff37d7a3c6e6a7267afe0ab29ca4ebfbf90285b8eea77b08da9e1217376b0` |
| `dataset_en.csv` | MD5 `196825ce723a632b1b117efc187b0147` |
| `dataset_es.csv` | MD5 `aef84f2b9c91e65325da48aaa6ff2909` |

## Setup

Requires Python 3.10 or newer (developed on 3.12).

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q          # unit tests; no model or raw data needed
```

Condition 0 (keyword baseline) needs no model:

```bash
python scripts/run_condition.py --cond 0
```

Condition 1 (direct LLM) calls the base model set in `configs/models.yaml`:
`gpt-oss:20b`, served locally by [Ollama](https://ollama.com) at
`http://localhost:11434/v1`. No API key is needed for it. Pull the model once,
and start Ollama **before** any LLM run (in a second terminal, or open the
Ollama app):

```bash
ollama pull gpt-oss:20b
OLLAMA_CONTEXT_LENGTH=16384 ollama serve
```

The larger context matters: the prompts of conditions 2 and up do not fit
Ollama's default 4,096-token window, and Ollama truncates long prompts
without an error.

Then:

```bash
python scripts/run_condition.py --cond 1 --limit 5    # smoke test on the first 5 answers
python scripts/run_condition.py --cond 1              # all 63 answers
python scripts/run_condition.py --cond 3              # same for conditions 2, 3, 4 and 4b
```

Each run prints its `run_id` and writes `results/<run_id>/`. Useful options:
`--model <provider>/<model>` to override the configured model, `--mock` to
test the plumbing with a canned response and no model (mock runs must never be
reported), `--no-cache` to bypass the response cache. `--help` lists the rest.
If Ollama is not running, the script stops with a message saying so.

Score a run, and optionally compare it with another:

```bash
python scripts/evaluate.py --run <run_id> --gold annotation/gold_provisional.csv
python scripts/evaluate.py --run <run_id> --gold annotation/gold_provisional.csv --compare <other_run_id>
```

This writes `metrics.json` and `metrics.md` into the run folder. Without
`--gold` it reads the unlabeled sheet `annotation/pilot_sheet.csv`, says that
gold is empty, and reports only the predicted label distribution and citation
validity.

Other entry points:

```bash
python scripts/validate_taxonomy.py          # check the taxonomy file
python scripts/annotation_sheet.py annotation/gold_provisional.csv   # validate the labeled sheet
python scripts/annotation_sheet.py --report annotation/gold_provisional.csv   # JSON progress and label counts
```

The Makefile wraps the same commands: `make test`,
`make baselines COND=1 ARGS='--limit 5'`, `make eval RUN=<run_id>`,
`make annotation-check`, `make annotation-report`.

To use a hosted model instead of Ollama, uncomment a provider in
`configs/models.yaml`, then `cp .env.example .env` and set the variable that
the provider's `api_key_env` names. `.env` is gitignored.
