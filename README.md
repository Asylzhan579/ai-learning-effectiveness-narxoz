# AI-Assisted versus Conventional Study

Crossover study with 20 university students (Narxoz University).
Authors: Mukhambet Asylzhan, Muktarhanuly Olzhas.

## Run

```bash
pip install -r requirements.txt
python run_all.py
```

This runs the unit tests, the analysis, the Monte Carlo check and builds all figures and tables.
If `latexmk` with `IEEEtran` is installed, it also builds `paper/main.pdf`.
With Docker: `docker build -t aistudy . && docker run --rm aistudy`.

## Data

`data/raw/responses.csv`: 40 sessions (20 students x 2 conditions) collected with Google Forms, identified only by codes.

| Column | Meaning |
|---|---|
| participant_id | P01-P20 |
| condition | AI or Conventional |
| module, period, sequence | module A/B, first or second session, order followed |
| pre_score, post_score, delayed_score | 0-10 |
| study_time_min | 0-30 |
| delayed_interval_days | 7 |

No pretrained model is used. Raw output logs are in `results/`.

## Pipeline

```
Google Forms -> responses.csv -> validation -> metrics, paired effects
             -> sensitivity, Monte Carlo -> tables, figures, paper
```

## Main results (AI minus Conventional, n = 20)

| Outcome | Difference | 95% BCa CI | exact p | Holm p |
|---|---|---|---|---|
| Normalized gain (primary) | +0.35 | -0.03, +1.12 | 0.246 | 0.401 |
| Day-7 score | -0.72 | -1.45, -0.23 | 0.034 | 0.101 |
| Gain per minute | +0.019 | -0.000, +0.055 | 0.200 | 0.401 |

There is no reliable evidence that AI assistance improved learning. The lower day-7 score is a weak signal.

## Limitations

Unbalanced order (14 of 20 used AI first), small sample, unknown gap between periods,
tool version and prompt-guide use not recorded.

## Files

| Path | Content |
|---|---|
| `src/process_data.py` | validation and statistics |
| `src/simulate.py` | Monte Carlo check |
| `src/make_assets.py` | figures and LaTeX tables |
| `tests/` | unit tests |
| `paper/` | final paper |
| `docs/response_to_reviewers.md` | answers to peer review |

Code: MIT License.
