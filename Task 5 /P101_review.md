# Task 5
# Anonymous Peer Review Report — Paper P101

*Locations are given as **page / section / column / paragraph** (L = left column, R = right column; paragraphs are counted from the top of the column). The PDF has no line numbers, so a paragraph or an equation/table/figure number is used instead.*

## 1. Paper Summary

The paper reports a pilot survey in which 27 university students, recruited through personal contacts, labelled 12 ChatGPT-generated emails (six phishing, six "legitimate-style") as phishing or legitimate, giving 324 classifications. From pooled confusion-matrix counts the authors report accuracy 79.3%, precision 76.2%, recall 85.2%, F1 80.5% and a false positive rate of 26.5%, and conclude that participants detected most phishing emails but also produced many false alarms. A second, separate component benchmarks a Python loop-based implementation against a Pandas vectorized one on a synthetic data-processing task at four workload sizes (100 to 10,000 records) and finds that the loop-based version has the lower median latency throughout. The authors acknowledge that, without human-written phishing controls, the study cannot show whether AI-generated phishing is harder to detect.

## 2. Strengths

**S1. Candid treatment of limitations.** Page 3, Section V-A (R) and Page 2, Section IV-A (R, last paragraph) state clearly that the sample is small and convenience-based, that no human-written phishing control exists, and that the 324 classifications are repeated observations from 27 people rather than independent responses. This restraint is commendable and makes the claims appropriately modest.

**S2. Internally consistent reporting of counts, and recall interpreted together with the false positive rate.** The counts in Fig. 2 (Page 3, L), Table I (Page 2, R) and Section IV-A (Page 2, R) agree (TP = 138, FN = 24, FP = 43, TN = 119). I recomputed Eqs. (1)-(2) from them and obtained the reported values. Section IV-B (Page 2, R and Page 3, L) rightly insists that recall and false positive rate be read together.

**S3. Good benchmarking hygiene and clear presentation.** Section III-C (Page 2, L-R) excludes warm-up runs, uses 30 evaluation runs per condition, reports percentiles and bootstrap confidence intervals, and tracks an error rate (Section IV-C, Page 3, L). The paper is clearly organised, the hedged language is appropriate, and Table I, Fig. 2 and Fig. 3 are legible.

## 3. Major Comments

### M1. Two unrelated studies are combined in one paper

*Location:* Abstract (Page 1, L, last third); Introduction, contribution (3) (Page 1, R, ¶1); Section III-C (Page 2, L bottom to R top); Section IV-C (Page 3, L bottom and R); Table II and Fig. 3 (Page 3, R); Conclusion (Page 4, L, ¶2).

**Concern.** The Python loop versus Pandas benchmark has no stated connection to phishing detection; Section III-C itself says it "measures processing efficiency rather than human phishing detection ability". It is absent from the pipeline in Fig. 1, and it occupies a large share of the results while the survey analysis remains thin. As written it weakens the coherence of the contribution.

**Recommendation.** Either remove the benchmark, or justify it explicitly (for example, as the cost of an automated feature-extraction step that could support a detector) and integrate it into the research questions, pipeline figure and conclusions. The space gained (see m1) should be used to strengthen the survey analysis.

### M2. Main human-subject results have no uncertainty quantification and no reference point

*Location:* Abstract (Page 1, L); Table I (Page 2, R); Section IV-A (Page 2, R, ¶3-4); Section IV-B (Page 2, R, ¶1).

**Concern.** Accuracy, precision, recall, F1 and false positive rate are given as point estimates only, although bootstrap confidence intervals are used for the benchmark (Section III-C). With 27 participants and 12 items, intervals are essential, and because responses are clustered within participants and emails (acknowledged in Section V-A) they must account for that clustering. The statement that participants were "relatively successful" (Section IV-B) has no comparator: with a balanced 6/6 design chance accuracy is 50%, and trivial strategies (for example always answering "phishing") give 100% recall at 100% false positive rate. Fig. 1 lists a "statistical analysis" step, but no inferential analysis is reported.

**Recommendation.** Report 95% intervals from a participant-level (and ideally email-level) bootstrap or from a mixed-effects logistic regression with random effects for participant and email. Test performance against chance, and add at least one reference (a trivial classifier and/or an automated detector evaluated on the same 12 emails).

### M3. Stimulus validity and item effects are not examined

*Location:* Section III-A (Page 2, L, ¶1-3); Section V-A (Page 3, R, ¶1-2); Title and Abstract (Page 1).

**Concern.** Only 12 emails are used, six per class, and the paper gives neither the prompts, model version and date, nor the emails themselves, nor any check that the labels or the realism of the stimuli were validated. Because the "legitimate-style" emails are also generated by ChatGPT, the design measures discrimination between two synthetic classes rather than the detection of AI-generated phishing as such, which the title and abstract suggest. With six items per class, a few items could drive the 43 false positives.

**Recommendation.** Provide the generation prompts and the stimuli (or an appendix/supplement), describe any validation of labels and realism, and report per-email accuracy and false positive rates. Add a sensitivity analysis that drops the most influential items, and moderate the title/abstract wording accordingly.

### M4. Metric definitions and interpretation

*Location:* Section III-B (Page 2, L, Eqs. (1)-(3)); Abstract (Page 1, L); Table I (Page 2, R); Section IV-A (Page 2, R, ¶3).

**Concern.** The false positive rate is reported prominently but never defined (only Eqs. (1)-(3) are given). The design fixes the phishing prevalence at 50% by construction, so precision (76.2%) and F1 depend on an artificial prevalence and say little about real inboxes, where phishing is rare. The pattern of high recall with a 26.5% false positive rate points to a liberal response bias, which is not discussed; accuracy, precision and recall cannot separate sensitivity from bias.

**Recommendation.** Define FPR = FP/(FP+TN) and give the TP/FP/FN/TN counts in Table I. Add signal-detection measures (d-prime and the response criterion) to separate sensitivity from bias, and state explicitly that precision and F1 are conditional on the 50% prevalence.

### M5. Research questions, hypotheses and positioning against closest work are missing

*Location:* Introduction (Page 1, L, ¶5, "further investigation is needed"); Section II (Page 1, R and Page 2, L, top); Section IV-B (Page 3, L, ¶2).

**Concern.** The introduction does not state research questions or hypotheses, and the gap is expressed only as a need for "further investigation". The related work is a list of studies without critical synthesis. Closest studies [3], [4] and [7] already examine human responses to GPT-generated or human-versus-GPT attacks, so the novelty of the present pilot is unclear. Section IV-B then declares direct numerical comparison with previous studies "inappropriate", leaving the results without any external benchmark.

**Recommendation.** State explicit research questions and testable hypotheses (for example, accuracy above 50%; difference in false positive rate), add a short table contrasting sample, stimuli and metrics with [3], [4] and [7], and state which comparisons are meaningful despite design differences.

### M6. Benchmark methodology, internal consistency and conclusions

*Location:* Section III-C (Page 2); Table II and Fig. 3 (Page 3, R); Section IV-C (Page 3, L bottom and R, ¶1-2).

**Concern.** (a) The benchmark task, data generation, hardware and Python/Pandas versions are not described, and the seed of the bootstrap is not given. (b) Table II is non-monotonic: the baseline median at 5,000 records (23.51 ms) is higher than at 10,000 (20.88 ms), and its p95 at 5,000 (53.74 ms) is about twice that at 10,000 (26.83 ms); latency falling as load grows suggests a measurement artefact (garbage collection, caching, background load, or too little warm-up) that should be investigated. (c) In Fig. 3 the plotted baseline median at 5,000 records and the plotted proposed median at 10,000 records appear to be about 25 ms, whereas Table II lists 23.51 ms and 22.52 ms; please check the figure and table against each other. (d) The confidence bands of the two implementations overlap at 5,000 and 10,000 records in Fig. 3, yet the text states that the baseline had lower median latency "at all four workload sizes" without a statistical test. (e) The mean, SD, p99 and confidence intervals announced in Section III-C are not reported in Table II. (f) The conclusion that vectorization gives no consistent advantage is unexpected and, with at most 10,000 records and an undefined task, is unlikely to generalise.

**Recommendation.** Describe the task, environment and seed; investigate the non-monotonic timings (for example, more runs, isolated machine, fixed CPU frequency); fix any table/figure mismatch; test differences with a bootstrap of the median difference or a rank test; report the announced statistics; and soften the conclusion or extend the workload range. The "Proposed" label in Table II should match the text ("Pandas vectorized").

### M7. Survey protocol, ethics and data availability are not reported

*Location:* Section III-A (Page 2, L, ¶1-4); Section V-A (Page 3, R); no data/code availability statement anywhere in the paper.

**Concern.** The paper does not describe the survey instrument or platform, the instructions, presentation order or randomisation, whether participants knew the 6/6 split (which affects response bias), participant demographics or prior security training, nor consent, ethics approval and data handling for a human-subjects study. Recruitment "through personal contacts" may also introduce acquaintance and social-desirability effects that are not listed in the limitations.

**Recommendation.** Add a short protocol paragraph covering these points, an ethics/consent statement, and a data and code availability statement (an anonymised link is sufficient for review).

## 4. Minor Comments

**m1. Page budget and layout** *(Page 1, top (title block); Page 4.)* There is a gap of roughly an inch between the title and the abstract on Page 1, and about 60% of Page 4 is blank (the text ends after the references at roughly 40% of the page height), while important analyses are missing. Use the available space for the additions suggested above.

**m2. Redundant citation** *(Page 1, Section II, R, ¶2, last sentence.)* The sentence beginning "Related research has also investigated the effectiveness of LLM-generated phishing messages ..." repeats the citation [3] of the previous sentence and adds no new information; merge or delete it.

**m3. Equation formatting** *(Page 2, Section III-B, L, Eq. (2).)* Precision and recall share one equation number; number them separately (or use sub-equations) so that each can be referenced, and add the equation for FPR (see M4).

**m4. Table I and Table II** *(Page 2, R (Table I); Page 3, R (Table II).)* Table I lacks confidence intervals and the confusion-matrix counts. In Table II the headers "Base Med." and "Prop. Med." are abbreviated without definition, "Prop." conflicts with the term "vectorized" in the text, and the number of runs per cell is not stated. Add units in the headers and the missing statistics.

**m5. Fig. 1** *(Page 2, R, top.)* The four-box flowchart is generic and the box "Statistical analysis and figures" does not correspond to any reported analysis. Consider showing stimulus creation, participant flow, and the metrics actually computed.

**m6. Fig. 2** *(Page 3, L, top.)* The confusion matrix shows raw counts only; add row-normalised percentages (recall and FPR are then directly visible) and a colour bar.

**m7. Fig. 3** *(Page 3, R.)* The x-axis is linear although the loads span two orders of magnitude, so the points at 100 and 1,000 records are squeezed together and the connecting lines imply interpolation; consider a logarithmic x-axis. Only medians are plotted; the p95 values of Table II could be added. The legend term "Proposed" should be consistent with the text (see m4). The use of different line styles and markers is welcome.

**m8. Reference formatting** *(Page 4, References [1]-[11].)* Style is inconsistent: [1] and [2] include "[Online]. Available" URLs and location strings (e.g., city and country before the publisher), whereas the other entries do not; publisher location is given for [7] and [11] but not elsewhere. Please unify the format and add DOIs consistently.

## 5. Final Recommendation

**Decision: Major Revision.** The topic is relevant and the authors are commendably honest about the limits of a small pilot, and the survey counts are internally consistent. However, the paper currently (i) combines the survey with an unrelated software benchmark, (ii) reports the main human-subject results without uncertainty or any reference point, (iii) leaves the stimuli, protocol and ethics undocumented, and (iv) contains internal inconsistencies in the benchmark results. These issues appear fixable with the additional analyses and documentation listed above, which is why I recommend Major Revision rather than Reject.
