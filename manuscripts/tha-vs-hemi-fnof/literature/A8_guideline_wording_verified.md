# A8: Guideline wording verified against source pages

Verified 2026-11-28. Only text actually retrieved is quoted. Sources were fetched from the allowed hosts; line breaks in the source were joined.

## A. NICE CG124, Hip fracture: management

URL: https://www.nice.org.uk/guidance/cg124/chapter/Recommendations
Page metadata: Published 22 June 2011; **Last updated 06 January 2023** (as shown on the guideline page).

- **A(1) 1.6.2 [2017]:** "Offer replacement arthroplasty (total hip replacement or hemiarthroplasty) to people with a displaced intracapsular hip fracture."
- **A(2) 1.6.3 [2023]:** "Consider total hip replacement rather than hemiarthroplasty for people with a displaced intracapsular hip fracture who:
  - were able to walk independently out of doors with no more than the use of a stick and
  - do not have a condition or comorbidity that makes the procedure unsuitable for them and
  - are expected to be able to carry out activities of daily living independently beyond 2 years. [2023]"
  - Verb: **Consider**. All three criteria are listed above.
- **A(3) 1.6.4 [2011]:** "Use cemented implants in people undergoing surgery with arthroplasty."
- **A(4) 1.6.8 [2011]:** "Consider an anterolateral approach in favour of a posterior approach when inserting a hemiarthroplasty." (Only recommendation on approach; it concerns hemiarthroplasty.)

## B. AAOS, Management of Hip Fractures in Older Adults (2021 CPG)

Source retrieved: https://www.aaos.org/hipfxcpg returned the guideline as a PDF directly (no separate PDF host was needed; PDF metadata: Creation 11 April 2024). Text extracted with pdftotext. Page numbers are the printed page numbers in the PDF.

- **B(1) Total arthroplasty vs hemiarthroplasty (p. 7):** "In properly selected patients with unstable (displaced) femoral neck fractures, there may be a functional benefit to total hip arthroplasty over hemi arthroplasty at the risk of increasing complications." Strength: **Moderate (Downgraded)**. Quality: High.
- **B(2) Cemented femoral stems (p. 8):** "In patients undergoing arthroplasty for femoral neck fractures, the use of cemented femoral stems is recommended." Strength: **Strong**. Quality: High.
- **B(3) Unipolar/bipolar hemiarthroplasty (p. 7):** "In patients with unstable (displaced) femoral neck fractures, unipolar or bipolar hemiarthroplasty can be equally beneficial." Strength: **Moderate**. Quality: Moderate.
- **B(4) Surgical approach (p. 8):** "In patients undergoing treatment of femoral neck fractures with hip arthroplasty, evidence does not show a favored surgical approach." Strength: **Moderate**. Quality: Moderate.

## C. DOI 10.1302/0301-620X.43B4.647

- `curl -sSI` to https://doi.org/10.1302/0301-620X.43B4.647: `HTTP/2 302`, `location: https://online.boneandjoint.org.uk/doi/10.1302/0301-620X.43B4.647`. The DOI resolves; the redirect host is not on the allowed list, so the landing page was not fetched.
- Metadata request (`Accept: application/vnd.citationstyles.csl+json`) failed: `curl: (56) CONNECT tunnel failed, response 403`. Title, author, journal, year, volume, issue and pages were **not retrieved**, so the expected Garden 1961 bibliographic details are unverified here.

## Verdict on manuscript sentences

- **S1** ("AAOS ... states that THA may give a functional benefit over HA, at the risk of more complications."): **Accurate in substance.** Source says "may be a functional benefit ... at the risk of increasing complications", for "properly selected patients", strength Moderate (downgraded). Optional fuller wording: "The AAOS guideline suggests that, in properly selected patients, THA may give a functional benefit over hemiarthroplasty at the risk of increasing complications."
- **S2** (NICE "advises that THA be considered in place of HA ... One criterion is walking independently out of doors with no more than a stick."): **Accurate.** Source: "Consider total hip replacement rather than hemiarthroplasty ... who were able to walk independently out of doors with no more than the use of a stick". The sentence correctly signals that this is one of three criteria.
- **S3** ("The AAOS guideline recommends cemented femoral stems, and the NICE guideline cemented implants."): **Accurate.** AAOS: "the use of cemented femoral stems is recommended" (Strong). NICE: "Use cemented implants in people undergoing surgery with arthroplasty" (1.6.4, 2011). Note that NICE's scope is arthroplasty generally, not stems specifically.

## Limits

- DOI metadata could not be retrieved (proxy refused the metadata request); the bibliographic details in the manuscript remain unverified against this source.
- The DOI landing host (online.boneandjoint.org.uk) was not fetched because it is not on the allowed list.
