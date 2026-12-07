# Adversarial review: Q-001

Reviewer sources: local store (titles and abstracts), PubMed E-utilities, and the trial snapshot at data/trials/current.jsonl.gz. ClinicalTrials.gov could not be reached through the proxy, so trial details are limited to snapshot fields (no primary outcome text). Every identifier below was retrieved and read in this session.

## Existing syntheses or analyses

- PMID 32794407, Circulation, 2020. Bangalore and colleagues' meta-analysis of routine revascularisation versus initial medical therapy in stable ischaemic heart disease: 14 trials, 14,877 patients, weighted mean follow-up 4.5 years. Death RR 0.99 (95% CI 0.90-1.09); non-procedural MI RR 0.76 (0.67-0.85); procedural MI RR 2.48 (1.86-3.31); trial sequential analysis. It used aggregate risk ratios stratified by stent and statin use, with no time-varying or RMST modelling. It predates ISCHEMIA-EXTEND, REVIVED-BCIS2 and ORBITA-2, so it is partly outdated, but it covers the same decision and the same outcomes in a target journal. Its reception included critical letters and a European Heart Journal commentary (PMID 34110408, 2021) on the biases of that meta-analysis.
- PMID 37949356, Hellenic Journal of Cardiology (entrez 2023-11), 28 RCTs, 20,692 patients. Cardiovascular death RR 0.79 (95% CI 0.69-0.90); MI RR 0.74; benefit increased with follow-up duration (p = 0.001) by meta-regression. Not a target journal, but it addresses the time-varying question crudely and reaches a conclusion that conflicts with the 2020 Circulation paper.
- PMID 39166630, European Journal of Clinical Investigation (2024), 19 RCTs, 8,616 patients, PCI versus OMT. CV death OR 0.77 (95% CI 0.62-0.96); benefit larger beyond 3 years of follow-up (p = 0.04). Same limitations: aggregate data, meta-regression for time.
- PMID 36265647, International Journal of Cardiology (2023), network meta-analysis of 18 RCTs comparing angiography-guided PCI, physiology-guided PCI and CABG with medical therapy in CCS without left main disease or reduced LVEF. CABG alone reduced MI (IRR 0.68, 0.52-0.90), cardiovascular death (IRR 0.76, 0.64-0.89) and all-cause death (IRR 0.87, 0.77-0.99). This already occupies the NMA structure, with aggregate incidence rate ratios.
- an out-of-store publication, JACC: Cardiovascular Interventions (2023), 18 trials, 16,908 patients, noncardiac mortality RR 1.09 (0.94-1.26), with meta-regression on follow-up duration. Addresses the ISCHEMIA-EXTEND mortality signal, not the cardiac outcomes.
- an out-of-store publication, Clinical Research in Cardiology (2025). Reconstructed IPD from Kaplan-Meier curves of 29 RCTs, 51,275 medically treated chronic CAD patients, single-arm natural history of all-cause death and MI, with risks rising after 5 years. This shows the reconstruction method has been applied to the control-arm substrate; it does not compare revascularisation with medical therapy.
- PMID 41210668, International Journal of Angiology (2025), 10 trials, 14,171 patients; PMID 41130952, Critical Pathways in Cardiology (2026), 28 RCTs, MI OR 0.84 (0.74-0.96). Both low-tier aggregate syntheses reaching mixed conclusions.
- PMID 30596995, European Heart Journal (2019), IPD meta-analysis of FFR-guided PCI versus medical therapy in stable lesions; PMID 40831380, European Heart Journal (2025), IPD meta-analysis of FFR versus angiography to guide PCI. The first covers the FFR-guided PCI versus medical therapy arm of the proposal with true IPD, though it predates ISCHEMIA, ORBITA-2 and REVIVED. The second is a different comparison (guidance method).
- PMID 40048661, European Heart Journal (2025), IPD analysis of REVIVED-BCIS2 and STICHES (1,912 participants), medical-therapy arms and incremental benefit of CABG or PCI in ischaemic LV dysfunction. This is a true IPD analysis covering the LV-function stratum of the proposal, with long follow-up (median 118 months in STICHES).
- PMID 41949523, JACC (2026), pooled analysis of EUROCTO and DECISION-CTO (518 patients); cardiac death or MI similar between groups over mean 3.1 years. Covers a CTO subset only.
- PMID 42789945, Journal of Food and Drug Analysis (2026), single-centre Taiwanese retrospective PSM cohort; no target-journal observational, trial-emulation or biobank analysis of the same question was found in the store or on PubMed in my searches.

I found no target- or general-journal meta-analysis, IPD, network or reconstructed-IPD analysis published in 2024 to 2026 of revascularisation versus medical therapy in chronic coronary syndrome across PCI and CABG with time-varying effects. My PubMed searches combined title terms for revascularisation, PCI, CABG, medical therapy and synthesis designs with target and general journal names for 2022 to 2026, and the store search covered the same journals from 2022. These searches may miss papers with unusual title wording, and the store search relies on title matching. The nearest target-journal syntheses are the 2020 Circulation paper (PMID 32794407) and, for sub-questions, the 2025 European Heart Journal IPD papers above.

Not retrieved in this session: the ISCHEMIA-EXTEND long-term report. The NEJM search did not return it, so I do not cite it or its figures. The Circulation editorial (an out-of-store publication, "If the Fates Allow: The Zero-Sum Game of ISCHEMIA-EXTEND") was retrieved but has no abstract, so I draw no inference from its content.

## Ongoing trials

From data/trials/current.jsonl.gz (snapshot fields only; primary outcomes not available here):

- NCT05824520 (ACCURATE II): coronary CT-derived FFR-guided strategy versus medical therapy, N 1,066, status RECRUITING, primary completion 2028-10-20.
- NCT07577518 (PIVOT): percutaneous intervention plus optimal drug therapy compared with drug therapy (title truncated in snapshot), N 2,301, NOT_YET_RECRUITING, primary completion 2030-04-27.
- NCT07349979 (PCI-GULF): PCI with GDMT versus GDMT alone in ischaemic cardiomyopathy with reduced LVEF, N 1,154, NOT_YET_RECRUITING, primary completion 2028-01-30.
- NCT03392415 (NOBLE-CTO): registry-based PCI in chronic total occlusion, N 2,000, ACTIVE_NOT_RECRUITING, primary completion 2025-10-01.
- NCT06930092 (IMPROVE-ICMP): PCI in ischaemic cardiomyopathy, N 158, RECRUITING, primary completion 2028-04-30.
- NCT04496648 (DANANGINA): PCI versus medical treatment for stable angina, N 450, UNKNOWN status, primary completion 2022-05-31.
- NCT07866404 (MPR-CAD): medical management versus partial revascularisation in diffuse multivessel disease, N 140, ACTIVE_NOT_RECRUITING, primary completion 2027-01-15.
- Completed and already published sources of the pooled evidence include NCT01132495 (FAME 2, N 1,170), NCT03742050 (ORBITA-2, N 439), NCT02062593 (ORBITA, N 230), NCT01760083 (EuroCTO, N 450) and NCT01078051 (DECISION-CTO, N 840, terminated). The ISCHEMIA (NCT01471522) and REVIVED-BCIS2 registrations were not confirmed by me in the snapshot, so I do not give details for them.

None of these is a trial designed to settle the whole-population question of long-term hard-outcome effects of routine revascularisation; PIVOT (2030) and PCI-GULF (2028) are the largest relevant ones and fall outside a 24-month window. ACCURATE II reports in about 24 months from today (October 2028 against 24 October 2026) and is a diagnostic-strategy trial. G3 is therefore not threatened by an ongoing trial, but is threatened by the existing meta-analytic literature (see below).

## Editor objections

1. Aggregate-data syntheses of this exact decision are plentiful. At least six comparisons in the store or on PubMed (PMIDs 32794407, 36265647, 37949356, 39166630, 41210668, 41130952) cover the same trials and outcomes, and two of them (37949356, 39166630) already report a follow-up-duration effect on cardiovascular death. An editor will ask what is new beyond reconstructing curves from the same trials.
2. Reconstructed IPD from published Kaplan-Meier curves cannot support effect-modification claims. Ischaemia burden, anatomy and LV function are mostly trial-level characteristics (ISCHEMIA enrolled moderate to severe ischaemia and excluded left main disease and low EF; REVIVED and STICH enrolled LVEF 35% or below; ORBITA trials are symptom trials). Subgroup curves are rarely published, so the modification would be ecological across trials and confounded by era, stent type, medical therapy and crossover.
3. Trial heterogeneity in outcome definitions (spontaneous MI versus peri-procedural MI definitions, cardiac versus cardiovascular death) limits what a pooled "spontaneous MI" outcome can mean; the published curves often report composite or all-MI outcomes.
4. The most credible new data on effect modification are held by the trialists. An IPD analysis of ISCHEMIA with REVIVED-BCIS2, STICHES and FAME 2 would be accepted over a reconstruction, as the 2025 European Heart Journal REVIVED/STICHES IPD paper (PMID 40048661) and the 2019 IPD paper (PMID 30596995) show.
5. Contestable results would split on trial selection (stable versus mixed populations, sham-controlled symptom trials versus event trials), which is already the substance of the published letters on PMID 32794407.

## Design objections

- Time-varying hazard ratios from reconstructed curves are feasible for all-cause death and MI, as an out-of-store publication shows, but not reliably for cardiac death or spontaneous MI, which many trials do not report as separate Kaplan-Meier curves. Reconstruction accuracy depends on numbers at risk, which the older trials often omit.
- A network over PCI, CABG, FFR-guided PCI and medical therapy mixes populations (CABG trials in multivessel disease with LV dysfunction or older eras, PCI trials with bare-metal and early DES). Transitivity is doubtful, and the 2023 network meta-analysis (PMID 36265647) already shows the large CABG versus angiography-guided PCI confounding by era.
- Restricted mean survival time is a reasonable alternative to hazard ratios when proportional hazards fail, and is a genuine methodological contribution; the design could answer a narrower question credibly: whether the benefit of revascularisation on MI and cardiac death emerges after 5 years in the trials with long follow-up, using only trials with extended follow-up (for example those with 5 to 10 years) and comparing PCI and CABG separately.
- Prespecified effect modification by ischaemia, anatomy and LV function would need to be reduced to between-trial meta-regression on a handful of trials, which has low power and an ecological bias; as written the design cannot credibly answer that part.
- A stronger option for the effect-modification question is a target trial emulation in a large registry or biobank, or a trial-collaborative IPD, which the owner could pursue as the alternative design.

## Verdict

Survives with a narrower angle.

The broad question is not scooped by a target-journal synthesis from 2024 to 2026, since the last target-journal aggregate synthesis of this decision I could verify is the 2020 Circulation paper (PMID 32794407), and no ongoing trial will settle the long-term question within 24 months. The question is, however, substantially occupied by lower-tier aggregate meta-analyses, one of which reports longer follow-up effects (PMIDs 37949356, 39166630), by a 2023 network meta-analysis (PMID 36265647), and by IPD analyses of the FFR-guided and LV-dysfunction strata (PMIDs 30596995, 40048661). The reconstructed-IPD method cannot support the stated effect-modification aims, so the proposal should be narrowed to the time-varying (RMST and flexible parametric) effect of revascularisation on MI, cardiac death and all-cause death in the long-follow-up trials, ideally by trial-level strata and with a pre-specified plan to add IPD from ISCHEMIA, REVIVED-BCIS2 and STICHES if the collaboration allows.

Suggested changes: G3 should remain a pass but be annotated that the 2020 Circulation meta-analysis (PMID 32794407) is over 24 months old while several lower-tier meta-analyses since 2023 overlap, so the pooled-evidence novelty test must state how much new follow-up and events the reconstruction adds. G5 should be recorded as at risk, not clean: the aggregate pooled comparison is close to a repeat meta-analysis of the same trials, and the case for G5 rests only on the time-varying method and on long-term follow-up data, so it should be flagged as conditional. Novelty should fall by one point (from the scorer's value, which I did not see). Equipoise should stay unchanged, because the published syntheses reach conflicting conclusions on cardiovascular death (PMIDs 32794407 against 37949356 and 39166630) and guideline positions were not examined in this review.


## Monthly adversarial check, 7 December 2026

Independent reviewer given only the PICO; sources were the store, PubMed E-utilities, the ClinicalTrials.gov API v2 and the web, accessed on 7 December 2026. Identifiers not held in the store are described rather than cited.

### Existing syntheses or analyses
- PMID 42998244 (JAMA, 7 November 2026): ISCHEMIA-EXTEND long-term survival after initial invasive or conservative management of stable coronary disease. A single-trial long-term answer to the central survival question, published one month ago, and it shifts the evidence base the proposal would pool.
- PMID 42998238 (Circulation, 7 November 2026): ISCHEMIA-CKD EXTEND, the same question in advanced CKD.
- Many aggregate-data meta-analyses of revascularisation versus medical therapy in chronic coronary syndrome: PMID 39166630 (Eur J Clin Invest, Dec 2024), 38961354 (BMC Cardiovasc Disord, 2024), 37949356 (Hellenic J Cardiol, 2024), 41130952 (Crit Pathw Cardiol, 2026), a 2023 JACC: Cardiovascular Interventions meta-analysis of noncardiac mortality (not stored, outside the domain filter) (JACC Cardiovasc Interv, 2023, noncardiac mortality), 36265647 (Int J Cardiol, NMA, 2023), 39745105 (Catheter Cardiovasc Interv, NMA, 2025), 40581179 (women, 2025), 41949523 (JACC, 2026, CTO quality of life). None retrieved is a reconstructed-IPD time-varying analysis in a target journal, but my search (title/abstract terms only) cannot show that none exists.

### Ongoing trials
- NCT07349979: PCI plus GDMT versus GDMT alone, ischaemic cardiomyopathy and reduced LVEF; 1154 estimated; primary completion 2028-01-30 (not yet recruiting). Overlaps the LV-function stratum only.
- No other adequately powered revascularisation-versus-medical-therapy trial in chronic coronary syndrome retrieved with completion inside 24 months. NCT05865600 (570, 2026-09-01) concerns perfusion-guided strategy, and I did not verify its comparison.

### Editor objections
- The defining trials have mature long-term follow-up; ISCHEMIA-EXTEND now exists, so the incremental information from reconstruction is small.
- Reconstructed IPD cannot support credible effect-modification claims by ischaemia burden, anatomy or LV function, because those covariates are not on Kaplan-Meier curves.
- Pooling PCI, CABG, FFR-guided and sham-controlled designs in one network breaks transitivity; outcome definitions (spontaneous MI, cardiac death) differ across trials.
- Crowded field; 2023 to 2026 meta-analyses reach similar conclusions, and a time-varying hazard story is a methods refinement, not a practice change.
- Population-level answers are better served by actual IPD (ISCHEMIA-led collaboration), which the owner may not control.

### Verdict
Survives with a narrower angle: the broad question is largely addressed by ISCHEMIA-EXTEND and the many meta-analyses, so retain only a true IPD or time-varying analysis of a specific unresolved stratum (for example reduced LVEF or left main) and re-score after reading PMID 42998244 in full.

### Main-session response

Objection partly holds: reconstructed IPD cannot test effect modification by covariates absent from Kaplan-Meier curves, so the primary analysis is restricted to strata reported as separate curves (LV function, left main) and ISCHEMIA-EXTEND (42998244) enters as the longest follow-up. Scores unchanged because novelty is already 2 and design 3.
