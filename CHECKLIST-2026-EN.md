# Academic Journal Technical Screening & Pre-Press Proofreading Checklist (2026 Edition)

**License:** CC-BY 4.0 (Creative Commons Attribution 4.0 International)  
**Maintainer:** QKCLAW Team (https://qkclaw.com)  
**Interactive Web Version (Zero-Upload):** https://qkclaw.com/en/tools/checklist/ · 中文版：https://qkclaw.com/tools/checklist/  
**Companion Free Tools:**
- OR / 95% CI / P-Value Consistency Checker: https://qkclaw.com/en/tools/or-ci-checker/
- DOI & Retraction Batch Verification: https://qkclaw.com/en/tools/doi-retraction-checker/
- In-Text Citation ↔ Reference Matcher: https://qkclaw.com/en/tools/citation-matcher/
- SI Units & Formula Notation Checker: https://qkclaw.com/en/tools/si-units-checker/

---

## Purpose

This open checklist standardizes two high-leverage quality gates for peer-reviewed scientific journals:

1. **Gate A — Desk Technical Screening (Pre-Peer-Review):** Catching fatal ethical, statistical, citation, and figure-integrity defects before spending peer-reviewer bandwidth.
2. **Gate B — Pre-Press Whole-Issue Galley Proofreading (20-Point Check):** Preventing typographical, pagination, running-head, cross-table, and re-typesetting regressions right before publication.

All items are discipline-aware and map to internationally recognized standards (ICMJE, EQUATOR Network / CONSORT / STROBE / PRISMA, WMA Declaration of Helsinki, Crossref / Retraction Watch, BIPM SI Brochure 9th ed., and GB/T 7714—2025 / GB 3100–3102 for Chinese-language journals).

---

## Gate A: Desk Technical Screening Checklist (Before Peer Review)

### 1. Research Ethics, Reporting Guidelines & Declarations
- [ ] **Ethics Approval:** Human studies state the institutional ethics committee name and protocol/approval number; animal studies specify IACUC/ethics approval and ARRIVE compliance.
- [ ] **Informed Consent:** Prospective clinical studies and identifiable case reports document written informed consent (or explicit waiver for retrospective anonymized cohorts).
- [ ] **Trial Registration:** Randomized controlled trials (RCTs) provide a prospective registry identifier (ClinicalTrials.gov `NCT...`, WHO ICTRP, or ChiCTR) matching primary outcomes.
- [ ] **Reporting Guideline Alignment:** RCT → CONSORT; Observational → STROBE; Systematic Review/Meta-analysis → PRISMA; Case Report → CARE; Animal → ARRIVE.
- [ ] **Mandatory Statements:** Funding / grant IDs, conflicts of interest (COI), author contributions (CRediT), and data/code availability statements are present and internally consistent.

### 2. Internal Numerical & Statistical Consistency
- [ ] **Sample Size Parity:** Total *N* and subgroup counts (`n1 + n2 = N`) match across Abstract, Methods, Results prose, CONSORT/PRISMA flow diagram, and Table 1.
- [ ] **Percentage Recalculation:** Reported percentages (`n / N × 100%`) match the raw numerator and denominator within rounding tolerance (`±0.1%`).
- [ ] **OR / HR / RR vs. 95% CI vs. P Value:** Point estimate lies inside its 95% CI and is symmetric on the natural-log scale; a 95% CI crossing `1.0` never pairs with `P < 0.05` (verify via Altman–Bland `SE = (ln U − ln L)/(2×1.96)`).
- [ ] **Descriptive Plausibility:** Reported mean lies within `[min, max]`; IQR satisfies `Q1 ≤ Median ≤ Q3`; SD/SE never mislabeled without clear notation (`mean ± SD` vs `median [IQR]`).
- [ ] **Baseline Balance & Test Choice:** Parametric tests (`t`-test, ANOVA) match normal-distribution claims; non-parametric tests (Mann–Whitney U, Kruskal–Wallis) match skewed medians/IQRs.

### 3. Reference Authenticity & Citation–Reference Parity
- [ ] **Zero Hallucinated DOIs:** Every DOI resolves cleanly via Crossref / `doi.org` (no stray internal spaces copied from PDFs; resolved title, authors, journal, and year match the cited entry).
- [ ] **Retraction & Expression-of-Concern Screening:** No cited reference carries a Crossref `updated-by` retraction notice or Retraction Watch retraction flag without explicit contextual justification.
- [ ] **Two-Way Citation Parity:** Every in-text citation marker (`[1–3]`, `(Smith, 2024)`) appears in the reference list, and every reference entry is cited in the main text (no orphan entries, skipped sequence numbers, or duplicate entries).
- [ ] **Standard Formatting:** Author–year or numbered sequence format complies with journal style (or GB/T 7714—2025 for Chinese journals, including dataset `[DS/OL]` and online access dates).

### 4. Figures, Tables & SI Units
- [ ] **Sequential Numbering & Callouts:** All figures and tables are cited in ascending order in the text; panel labels (`A`, `B`, `C`) match captions.
- [ ] **Visual Integrity & Resolution:** Micrographs include readable scale bars; no obvious panel duplication/splicing; resolution suitable for press reproduction (≥300 dpi for halftones, ≥600 dpi for line art).
- [ ] **SI Units & Mathematical Typography:** Physical variables italicized, units and mathematical operators (`d`, `e`, `i`, `sin`, `log`) roman; non-SI legacy terms (`rpm`, `ppm`, `wt%`) normalized per BIPM SI / GB 3100; tolerance ranges bracketed (`(82.4 ± 4.2) cm`); denominator compound units parenthesized (`W/(m·K)`).

---

## Gate B: Pre-Press Whole-Issue Galley PDF 20-Point Proofreading Checklist

### Structural & Issue-Level Consistency (Items 1–7)
1. **Cover, Spine & Masthead:** Volume, issue, publication year/month, ISSN/CN numbers, and editorial board dates match across cover, inside cover, and colophon.
2. **Table of Contents (TOC) ↔ First Pages:** Every article title, author list, and starting page number in both Chinese and English TOCs matches the actual article opening page.
3. **Continuous Pagination:** No missing, duplicated, or out-of-order page numbers across the full issue PDF.
4. **Running Headers & Footers:** Odd/even running headers correctly show journal title, year, volume/issue, author/short title, and page numbers (no leftover template text from the previous issue).
5. **DOI & Citation Line:** Article DOI suffix, received/revised/accepted dates, and "Cite as" citation block match the article metadata and pagination.
6. **Bilingual Metadata Parity (Bilingual Journals):** Chinese and English titles, author names/order, affiliation indices, fund IDs, keywords, and abstract sample sizes/primary metrics agree exactly.
7. **Section Rubrics:** Each article sits under the intended column/rubric header consistently in TOC and body.

### Typography, Equations & Tables (Items 8–14)
8. **Double-Column Flow & Reading Order:** No broken sentences across column breaks, page turns, or wide-table wraps.
9. **Math & Chemical Typography:** Subscripts/superscripts (`H₂O`, `R²`, `10⁻⁴`), Greek letters, minus signs (`−` vs hyphen `-`), and vector/matrix bold-italics did not corrupt during PDF export.
10. **Table Alignment & Spanning Tables:** Continued tables (`Table 2 (Continued)`) repeat headers properly; decimal points and units in column headers align; footnotes (`a`, `b`, `*`) match table body symbols.
11. **Figure Labels & Overlaps:** Axis labels, legends, and embedded text are neither clipped nor overlapping; color-blind-critical series remain distinguishable in print.
12. **Typography & Whitespace:** No missing/garbled glyphs (`□`, ``, Mojibake), orphan headings at column bottoms, or unintended blank gaps.
13. **Terminology & Abbreviation Consistency:** Key domain terms and acronyms remain consistent across title, abstract, main text, figures, and tables.
14. **Numerical Consistency Across Sections:** Key findings in Abstract, Results text, tables, and Conclusion agree to the same decimal precision.

### References, Links & Post-Revision Regression (Items 15–20)
15. **Reference Continuity & En-Dashes:** Numbering runs cleanly from `[1]` to `[N]`; page ranges use en-dashes (`15–28`), not hyphens.
16. **URL / DOI Line Breaks:** Line breaks in long URLs/DOIs do not inject stray hyphens or spaces.
17. **Fund & Grant Numbers:** Grant IDs contain no transposed digits or missing prefixes.
18. **Text-Layer Integrity:** Press PDF retains selectable text layer (not accidentally outlined/rasterized without warning) for XML/indexing downstream.
19. **Proof-Revision Diff (Re-Typesetting Check):** Every correction marked in Round 1 was executed by the typesetter without introducing adjacent-line regressions.
20. **Final Sign-Off Log:** All unresolved queries are logged with editor confirmation before release to printer/XML vendor.

---

## Citation

> QKCLAW Team (2026). *Academic Journal Technical Screening & Pre-Press Proofreading Checklist (2026 Edition)*. Zenodo. https://qkclaw.com/en/tools/checklist/
