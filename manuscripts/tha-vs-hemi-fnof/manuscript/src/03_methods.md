## Materials and Methods

### Study design and setting

This non-randomised comparative cohort study was conducted in one orthopaedic unit of a government tertiary-care teaching hospital in western India, from September 2023 to January 2026. The institutional ethics committee approved the protocol on 24 September 2024 (Research Review Committee-1, Government Medical College, Surat; protocol No. 1214/24; approval No. GMCS/STU/RRC-1/Approval/18465/25). Patients operated on before that date were included retrospectively from the unit's records, and those operated on after it were enrolled prospectively **[AQ1: number in each group operated on before 24 September 2024; source of their follow-up scores; confirm the approved protocol covered retrospective inclusion]**. Written informed consent was obtained from every participant **[AQ1: confirm for the patients included retrospectively]**. The report follows the Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement for cohort studies [@strobe].

### Participants

Patients aged 55 to 70 years with an intracapsular fracture of the femoral neck who were medically fit for surgery were eligible. Patients with an ipsilateral lower-limb fracture, an acetabular fracture or a spinal injury were excluded. About 50 patients were assessed **[AQ3: exact number, and why the others were not included]**. The sample was the number planned for the dissertation, 21 patients in each group; no formal sample-size calculation was performed.

The procedure was not randomised. One senior surgeon performed every operation and chose the procedure on clinical grounds in the course of routine care.

### Pre-operative assessment

Fractures were classified on an anteroposterior pelvic radiograph according to Garden [@garden]. Pre-injury walking ability and activity level were recorded from the history **[AQ21: definitions]**. Cognition was assessed with the Short Portable Mental Status Questionnaire [@pfeiffer] and socio-economic class with the modified Kuppuswamy scale.

### Surgical technique

All operations were performed in the lateral decubitus position through a posterior approach, under spinal anaesthesia in 40 patients and general anaesthesia in two, both in the HA group. Cefoperazone–sulbactam 1 g was given intravenously before the skin incision. The short external rotators and posterior capsule were raised as a single myocapsular flap.

In the THA group an uncemented hemispherical porous-coated shell was press-fitted and augmented with screws, and a polyethylene liner and an uncemented hydroxyapatite-coated femoral stem were implanted **[AQ5: manufacturer, head size and bearing]**. In the HA group a cemented prosthesis was implanted, bipolar in 20 patients and unipolar in one **[AQ5: manufacturer, stem, head and cementing technique; use of tranexamic acid]**. In both groups the myocapsular flap was repaired to the greater trochanter through drill holes, and the wound was closed over a suction drain.

### Post-operative care

After surgery, patients received intravenous ceftriaxone–sulbactam 1.5 g twice daily for five to seven days, with amikacin for up to five days. Oral amoxicillin–clavulanate and linezolid followed until suture removal at two weeks. Subcutaneous enoxaparin 60 mg was given once daily from the first post-operative day until discharge, at about day five. Weight bearing with a walker began on the second post-operative day in every patient.

### Outcome measures

Patients were reviewed at two weeks, one month, three months and six months. The main outcome was the Harris Hip Score (HHS; 0 to 100, higher scores indicating better function) [@harris] at six months. A score of 90 to 100 was graded excellent, 80 to 89 good, 70 to 79 fair and below 70 poor.

Secondary outcomes were the HHS at the earlier visits, the Katz index of independence in activities of daily living at six months [@katz], operative time from skin incision to closure, and intra-operative blood loss. Blood loss was estimated from the suction volume, less the irrigation fluid, plus a visual estimate of swab saturation. Drain output was not included. Dislocation, surgical-site infection, limb-length discrepancy, stem loosening, acetabular erosion and re-operation were recorded at each visit **[AQ9: method of measuring limb length]**. Radiographs were taken at each visit, but radiographic measurements were not analysed.

### Bias

Allocation and outcome assessment were not blinded. The HHS and the Katz index were recorded by one resident of the treating team, who knew which operation had been performed **[AQ20: original or modified score; who estimated blood loss]**. The same approach, follow-up schedule and proforma were used in both groups. Selection bias was not addressed by design.

### Statistical analysis

Continuous variables are presented as mean (standard deviation [SD]) and were compared with Welch's t test. Differences in means are given with 95% confidence intervals (CI). Blood loss was skewed, so it is also given as median (interquartile range) and was compared with the Mann–Whitney U test. Categorical variables were compared with Fisher's exact test, or the Fisher–Freeman–Halton exact test for more than two categories. Differences in proportions are given with Newcombe 95% CI. Baseline balance was also summarised with standardised differences; values above 0.2 were taken to indicate imbalance.

We took the six-month HHS as the main comparison **[AQ17: the approved protocol is said to name a primary outcome; quote it and its time point]**. All other comparisons are exploratory and unadjusted for multiplicity. Two sensitivity analyses are reported. First, the six-month difference was adjusted for comorbidity, pre-injury activity, age and sex by linear regression with heteroscedasticity-consistent (HC3) standard errors. Second, each patient's gain in HHS from two weeks to six months was compared between the groups. Analyses were performed with Python 3.11, SciPy 1.17 and statsmodels 0.15.
