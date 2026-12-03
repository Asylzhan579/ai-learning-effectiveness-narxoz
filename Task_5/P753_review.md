# Anonymous Peer Review Report — Paper P753

*Locations are given as **page / section / column / paragraph** (L = left column, R = right column; paragraphs are counted from the top of the column). The PDF has no line numbers, so a paragraph or an equation/table/figure number is used instead.*

## 1. Paper Summary

The paper proposes a reproducible sock-puppet audit pipeline for YouTube Shorts with three research questions: whether the share of AI-generated videos is higher in child-profile than in adult-profile feeds (RQ1), whether dwelling on AI-generated videos raises their later share more than dwelling on human-made videos (RQ2), and whether a multimodal detector improves macro-F1 over a metadata-only baseline by at least 0.05 (RQ3). Effects are estimated with 95% percentile bootstrap intervals, with Welch's t-test as a secondary check and three data-quality guardrails. The pipeline is demonstrated on a clearly labelled synthetic log (20 sessions, 12 accounts, 40 test videos) in which it recovers positive effects for all three questions (+15.9 pp, +17.8 pp, +0.294 macro-F1) and all guardrails pass. The authors state that no empirical claim about YouTube is made.

## 2. Strengths

**S1. Transparency and formal problem formulation.** The synthetic nature of the data is stated in the abstract, Section III-A (Page 2, R) and Section IV-A (Page 3, L), and conclusions are hedged accordingly. Section II-B (Page 2, L, Eqs. (1)-(4)) defines the effect measures and units of analysis precisely, including a sensible argument that videos within one feed are not independent.

**S2. Thoughtful experimental design.** The three-arm watch-policy design with an active human-dwell baseline and a passive no-dwell control (Section II-B, Page 2, L; Table II, Page 3, top) is a good idea, and the authors openly discuss that the no-dwell control also drifts upwards (+4.2 pp, Section III-C, Page 3, L). Data-quality guardrails (Table I, Page 2, R) are specified before interpreting effects, and warm-up sessions are discarded.

**S3. Clear structure, consistent numbers and a good Threats-to-Validity section.** The abstract, Table II and the text agree (for example, +15.9 pp, +17.8 pp, +0.294; the Welch statistic t = 7.57 is approximately consistent with the reported means, SDs and sample sizes, which I recomputed). Section IV-A (Page 3, L-R) separates internal, external and construct validity, and Figs. 2-3 show confidence intervals and sample sizes.

## 3. Major Comments

### M1. Framing exceeds the evidence, and validation on synthetic data is partly circular

*Location:* Title and Abstract (Page 1); Section III-B (Page 2, R, last paragraph); Section III-C (Page 3, L, last paragraph); Section IV-B (Page 3, R, ¶1).

**Concern.** The title and the contributions promise "prevalence and algorithmic amplification", but all numbers are simulated. The statement that the pipeline "accurately recovers positive effects for RQ1-RQ3" (Section IV-B) shows only that the code returns effects that the simulator injected; it does not validate the inference (type-I error, confidence-interval coverage, power) or the measurement model. Likewise, the guardrails "pass" (Section III-C: 2% unavailable videos, kappa = 0.76) on data whose generator presumably controls these quantities, so the check demonstrates that the code runs, not that the thresholds are appropriate. The simulator itself (distributions, injected effects, seed) is not described.

**Recommendation.** Reframe the title and abstract as a protocol/pipeline paper, or add real pilot data. Describe the generator. Add a simulation study with null effects and varying effect sizes and sample sizes, reporting false-positive rate, interval coverage and power; and inject guardrail violations to show that each guardrail actually triggers.

### M2. Statistical validity for small samples and nested data (RQ1 and RQ2)

*Location:* Section II-B (Page 2, L, paragraph after Eq. (1), and Eq. (6)); Table I (Page 2, R); Table II (Page 3, top); Section III-A (Page 2, R).

**Concern.** (a) RQ2 uses four accounts per arm. A percentile bootstrap on four observations per arm has only 35 distinct resamples per arm, so intervals such as [14.0, 22.1] are unreliable; the guardrail "at least 3 sessions/accounts per arm" (Table I) is too weak to ensure valid inference. (b) For RQ1 the unit is the session (n = 8 and 12), but sessions from the same account are likely correlated and the number of accounts per profile type is not stated (pseudoreplication). (c) The abstract says Welch's t-test is a secondary check, but Table II reports it only for RQ1. (d) Three research questions are tested without any statement about multiplicity, and the one-sided test is paired with two-sided intervals without comment. (e) RQ2 reduces each account's trajectory to the session-5 endpoint (Eq. (3)), although Fig. 2b shows sessions 0-5.

**Recommendation.** State the number of accounts per profile type and use account-level or cluster-robust analysis (cluster bootstrap or a mixed model with an account random effect); justify sample sizes with a power analysis and raise the minimum-sample guardrail; report the secondary test for every RQ, or remove the claim; comment on multiplicity and on one-sided versus two-sided inference; and consider a growth-curve or mixed-effects model for sessions 0-5.

### M3. RQ3: weak baseline, incomplete model description, and an ablation that contradicts the framing

*Location:* Abstract (Page 1, L); Section II-B (Page 2, L, last lines and Eqs. (4)-(5)); Section III-A (Page 2, R); Fig. 3 and Section III-C (Page 3, L, ¶1-2).

**Concern.** The metadata-only baseline is easy to beat. The ablation shows that the visual-only model (0.875) equals the full multimodal model (0.875), so the benefit of multimodal fusion, which the abstract and RQ3 emphasise, is not supported; a fair comparison would include a visual-only baseline and an existing pretrained detector of AI-generated video. The classifier is under-specified: "Multimodal fusion combines visual, audio, and metadata features [14]" cites a survey instead of describing the feature extractors, fusion strategy, training/test split, regularisation strength and class balance. The 0.05 threshold is not justified, and it is unclear whether it applies to the point estimate or to the lower interval bound (Section III-C uses both). The interval comes from resampling 40 test videos only, which ignores training variability and possible leakage between videos of the same channel.

**Recommendation.** Add visual-only (and, if possible, an off-the-shelf detector) as baselines, describe features, fusion, split and hyperparameters, justify and state the decision rule precisely, and use repeated cross-validation or channel-grouped splits with intervals that reflect training variability.

### M4. Measurement model for the AI share and for the dwell policies is unclear

*Location:* Section II-A (Page 1, R, last paragraph); Section II-B (Page 2, L, Eq. (1) and ¶1); Fig. 1 (Page 2, top L); Title (Page 1).

**Concern.** Eq. (1) requires the number of AI-generated videos among all 100 Shorts of each session, yet only "a separate video subset" is labelled by two annotators (MP2). If the session-level share is computed with the classifier of RQ3, RQ1 and RQ2 inherit its misclassification error and become circular with RQ3; if it comes from human labels, the feasibility of labelling 100 Shorts per session is not discussed. The AI-dwell and human-dwell policies also need to know, at run time, which videos are AI-generated; how this is obtained (detector, pre-labelled pool, oracle) is not stated and could confound RQ2. "AI-generated" (fully synthetic versus AI-assisted) and "child-directed" are not defined, and RQ1 compares feeds of child profiles, which is not the same as measuring child-directed videos as the title suggests.

**Recommendation.** Specify exactly how the AI share and the dwell decisions are obtained, and quantify the effect of labelling error (for example, misclassification correction or a sensitivity analysis). Define the key terms and align the title with what is measured.

### M5. The audit protocol is under-specified for validity and reproducibility

*Location:* Section II-A (Page 1, R); Section II-C (Page 2, R); Table I (Page 2, R); Section IV-A, Construct validity (Page 3, R).

**Concern.** The paper does not state how child and adult profiles are created (declared age, supervised accounts, language and region, device or browser, network location), what the 20 cold-start sessions do, how a "dwell" is defined (time thresholds, interactions), session length and spacing, or whether accounts are randomly assigned to arms. Personalisation drift that is independent of dwelling (the +4.2 pp drift of the no-dwell arm) is noted but not modelled. Compliance with platform terms for minors and automated accounts, and the planned release of recorded feeds, are not discussed in the ethics statement ("No real children or personal user data were involved").

**Recommendation.** Add a protocol subsection (or table) with these details, address randomisation, and extend the ethics paragraph to platform terms and data release.

### M6. Novelty claim and related work

*Location:* Introduction (Page 1, L, ¶1 and the paragraph beginning "Gap").

**Concern.** The statement "To our knowledge, existing audits do not measure ..." is a strong claim without a described literature search, and the related work is confined to the introduction. The relevance of [3] and [4] (deepfake and face-manipulation detection) to AI-generated child-directed Shorts is not argued, and there is no discussion of detectors for fully synthetic video or of sock-puppet methodology beyond [5].

**Recommendation.** Add a short related-work paragraph with a transparent search description, position the work against [6]-[9], and justify or replace [3], [4] as evidence for detector progress and as baselines.

## 4. Minor Comments

**m1. Panel labels in Fig. 2** *(Page 2, R (Fig. 2) and Page 2, R/Page 3, L (Section III-C).)* The caption and text refer to panels (a) and (b) and to "Fig. 2a"/"Fig. 2b", but the panels carry no (a)/(b) labels. Fonts in the legends and axes of panel (b) are also very small for print, and the y-axis there starts at about 25%; please add labels, enlarge fonts and note the truncated axis.

**m2. Fig. 1** *(Page 2, top of the left column.)* The label "MP1" overlaps the box border, text is very small, the direction of the arrows around "Bootstrap RQ1, RQ2", "Log. reg. RQ3" and "Metrics .csv" is hard to follow, and the warm-up, guardrail and dwell-policy components described in Section II-A are not visible.

**m3. Fig. 3** *(Page 3, left column.)* The y-axis label uses a hyphen in "0-1" (use an en dash); consider drawing the decision line at baseline + 0.05 to make the RQ3 rule visible, and report n per class of the test set.

**m4. Table II** *(Page 3, top (full width).)* Rows mix medians (IQR) and means with SD without explanation, the row label "Same, mean ± SD" is unclear, and the Welch test appears only for RQ1. Add the p-values or a note for RQ2 and RQ3.

**m5. Decision rules in the contributions** *(Page 1, R, contribution bullet (1) versus Section II-B (Page 2, L).)* The contribution claims "decision rules" for the three research questions, but an explicit pre-specified rule appears only for RQ3 (ΔF1 ≥ 0.05); the rule for RQ1 and RQ2 (confidence interval above zero) appears only in Section III-B. Likewise, "fair" (bullet 3) is asserted without argument.

**m6. Kappa threshold attribution** *(Page 2, Section II-B, L, last paragraph (reference [13]).)* Landis and Koch label kappa values of about 0.61-0.80 as "substantial"; the threshold 0.70 is therefore the authors' own choice and should be justified as such rather than attributed to [13].

**m7. Notation** *(Page 2, Section II-B, L, Eqs. (3), (4), (5) and (6).)* The index a denotes an account in Eq. (3) but a group in Eq. (6), where a and c are not defined; if a and c denote adult and child, the numerator is negative for the reported effect, contrary to Eq. (2) and t = +7.57. The superscripts "mm" and "meta" in Eq. (4) and the degrees of freedom in Eq. (6) are undefined. Eq. (5) is described as L2-regularised but contains no penalty term.

**m8. Repository reference** *(Page 2, Section II-C (R) and Section III-A (R, last sentence).)* The configuration file and release v1.0 are mentioned without any (anonymised) link, so the reproducibility claim cannot be checked during review; please provide an anonymous repository or supplementary material.

**m9. Page budget** *(Page 4; Page 1, top.)* Only six references occupy the top of the left column of Page 4 and the remainder is blank (and there is a gap of about an inch below the title on Page 1), while Sections II-III lack details noted above; the space could be used for the simulation study and protocol description.

## 5. Final Recommendation

**Decision: Major Revision.** The paper is carefully structured, openly honest about its synthetic data, and formalises the research questions well. In its present form, however, it demonstrates only that code recovers injected effects; the statistical treatment of small and nested samples, the measurement model for the AI share, the RQ3 baselines and model description, and the audit protocol need substantial work. These are addressable, for example by reframing the paper as a protocol paper with a simulation study or by adding a small real pilot, so I recommend Major Revision.
