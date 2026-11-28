# R4 reference audit

Checked: refs.json (30 entries) against the printed list in out/sections/07_references.md, and each entry against its PubMed record. Source: PubMed (metadata retrieved from PubMed via the PubMed connector on 2026-11-28; articles retrieved from PubMed are the basis of every status below).

Result: 28 OK, 2 CANNOT VERIFY, 0 ERROR. The refs.json text and the printed list are identical for all 30 entries. Diacritics are preserved in all names (Törnkvist, Söderqvist, Sköldenberg, Gøtzsche, Kärrholm, Bülow, Bodén, Sjöö). No double full stops found.

| key | ref no. | PMID | status | exact problem | corrected reference |
|---|---|---|---|---|---|
| garden | 17 | none | CANNOT VERIFY | Not in PubMed. Title search ("low-angle fixation femoral neck") returned 0 hits; citation lookup (Garden, J Bone Joint Surg Br, 1961, vol 43, p 647) returned no PMID. Not verified and not guessed. | |
| nice2023 | 10 | none | CANNOT VERIFY | NICE guideline CG124 is not a PubMed record (pmid null), so it cannot be checked against PubMed. Check against the NICE website. | |
| cooper1992 | 1 | 1421796 | OK | None. Note: the PubMed record returned no name-suffix field, so the "3rd" in "Melton LJ 3rd" was not checked. | |
| rath2017 | 2 | 28577286 | OK | None. | |
| bartels2022 | 3 | 35700073 | OK | None. | |
| blomfeldt2007 | 4 | 17322427 | OK | None. | |
| hedbeck2011 | 5 | 21368076 | OK | None. | |
| health2019 | 6 | 31557429 | OK | None. Collective "HEALTH Investigators" then the first six named authors match PubMed. | |
| ekhtiari2020 | 7 | 32732709 | OK | None. | |
| cochrane2022 | 8 | 35156194 | OK | None. | |
| aaos2022 | 9 | 36200817 | OK | None. Pages e1291-e1296 abbreviated to e1291-6 (house style). | |
| chammout2019 | 11 | 31334466 | OK | None. | |
| macheras2024 | 12 | 37932231 | OK | None. | |
| sonaje2018 | 13 | 29030710 | OK | None. | |
| chatterji2022 | 14 | 36312669 | OK | None. | |
| prasad2025 | 15 | 40964547 | OK | None. | |
| strobe | 16 | 18064739 | OK | None. Collective "STROBE Initiative" matches. | |
| pfeiffer | 18 | 1159263 | OK | None. | |
| whobmi | 19 | 14726171 | OK | None. Collective "WHO Expert Consultation" matches. | |
| harris | 20 | 5783851 | OK | None. No DOI in PubMed, as expected. | |
| katz | 21 | 14044222 | OK | None. | |
| burgers2012 | 22 | 22623062 | OK | None. | |
| tang2020 | 23 | 33302984 | OK | None. | |
| singh2016 | 24 | 27286675 | OK | None. | |
| perry2016 | 25 | 27122469 | OK | None. | |
| hansson2020 | 26 | 31735103 | OK | None. | |
| he2023 | 27 | 37154088 | OK | None. | |
| chammout2017 | 28 | 27967333 | OK | None. | |
| enocson2009 | 29 | 19404800 | OK | None. | |
| migliorini2020 | 30 | 32170452 | OK | None. | |
