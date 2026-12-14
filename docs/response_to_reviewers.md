# Response to Reviewers, Paper P675

We thank both reviewers and the instructor. The main change: all synthetic results were removed and replaced with data from 20 students.

## Reviewer 1

| Comment | Response |
|---|---|
| Synthetic data cannot show an effect | Fixed. Results now come from real sessions. Simulation is used only to check the method (Sec. III-E). |
| Planned study not conducted | Fixed. The study was run; deviations from the plan are reported (Sec. II-A). |
| Abstract should state data status | Rewritten for the real data. |

## Reviewer 2

| Comment | Response |
|---|---|
| M1 Monte Carlo instead of one run | Done: null, three effect sizes, period, carry-over, lost pairs (Table V). Real data are now the main result. |
| M2 Generator not specified | The data generator was removed. The simulation model is stated in Sec. III-E and `src/simulate.py`. |
| M3 Sample size, "pre-specified" | Detectable effect and required sample size reported. "Pre-specified" removed. No registration exists. |
| M4 Period, sequence, carry-over | Period and module adjustment and a sequence table added. Carry-over cannot be removed; the gap is not recorded. A regression on paired differences is used instead of a mixed model (complete pairs only). |
| M5 Prompt-guide confound | Stated as a construct validity limit. Tool version and adherence were not recorded. Matching instruction is future work. |
| M6 Outcome definitions | Added d minus post and post-test adjustment; sensitivity without pre-test >= 8; efficiency now uses normalized gain; 30-minute limit stated. |
| M7 Tests and multiplicity | Two-sided tests, Holm correction, exact permutation, BCa intervals, no hypothesis for study time. |
| M8 Guardrails | Count per condition instead of a percentage; injected errors moved to unit tests. No real record was rejected, so no over-cap sensitivity was needed. |
| Minor 1-2 | New title; "honest" removed. |
| Minor 3, 5 | Command shown in monospace; the old parameter table was removed. |
| Minor 4, 6, 7 | Old notation, percentiles and text removed; n stated in captions. |
| Minor 8 | Added crossover (Jones and Kenward; CONSORT extension) and bootstrap (Efron and Tibshirani) references. |
| Minor 9 | Authors and repository are shown because this is the camera-ready version. |

## Instructor

| Comment | Response |
|---|---|
| Threats to Validity | Sec. IV-B. |
| Baseline comparison table | Table I. |
| Future work | Sec. V. |
| Academic hedging | Claims worded within the limits of this sample. |
