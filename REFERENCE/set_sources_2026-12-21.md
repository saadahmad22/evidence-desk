# Set sources read in full for step-4 packages, 2026-12-21

Each file below was fetched once by script on 2026-12-21 (`curl -L`, `pdftotext -layout`), and the text read from the saved copy.
A package under `criteria/sets/<id>/0.1.0/` quotes these pages; the sha256 is of the file as served. A page that served a
challenge instead of the document is listed as NOT REACHED and no package is built from it.

## ftse-yasaar
- FTSE Yasaar Global Equity Shariah Index Series, Ground Rules, v4.6, February 2026 (19 pages): https://www.lseg.com/content/dam/ftse-russell/en_us/documents/ground-rules/ftse-yasaar-global-equity-shariah-index-series-ground-rules.pdf
  sha256 of the PDF as served: cb8273205a1276489fa2f984424c33d50cba3f5b56f5886c5b57a19d641cc021
- Yasaar Shariah Supervisory Board opinion, 2024-02-02 (1 page): https://www.lseg.com/content/dam/ftse-russell/en_us/documents/other/ftse-global-equity-shariah-index-series-fatwa.pdf
  sha256: 9e1c22246bd4ed7daa7aac46016785df325be3b98e6b949cff4c5a1284dc9d4b

## psx-meezan
- All Shares Islamic Index of Pakistan, index brochure dated 2026-06-03 (15 pages): https://www.psx.com.pk/psx/themes/psx/uploads/brochure-all-shares-Islamic-index-of-pakistan-03-06-26.pdf
  sha256: 8b5a3ceb2d8f6a507b868d91cc643cbb5f87b3daa6889df07aa20091f088719c
- The undated brochure file (14 pages; not cited by a package), sha256 452cc905909046386e84b1e12c8eb0193aa83b7505060e076fd994a881cc3857: https://www.psx.com.pk/psx/themes/psx/uploads/brochure-all-shares-Islamic-index-of-pakistan.pdf
- PSX notice PSX/N-244, 2026-02-26, Revision of KMI Indices Shariah Screening Methodology: https://dps.psx.com.pk/download/attachment/271129-1.pdf
  sha256: 5f827276523e750078c29e6abec72cdae3811eb05a91752df0f9db14cd0e875b

## msci-islamic-m: NOT REACHED
- MSCI Islamic Index Series Methodology, December 2025: https://www.msci.com/indexes/documents/methodology/2_MSCI_Islamic_Index_Series_Methodology_20251211.pdf
  Served a reCAPTCHA challenge page on 2026-12-21; two other msci.com paths answered 404. Nothing was read; the package stays open.

## What the Ground Rules' financial ratios do not contain
FTSE Yasaar Ground Rules v4.6, rule 4.3.2, lists four financial ratios, A to D: debt, cash and interest-bearing items, accounts receivable and cash, and interest and non-compliant income. None of the four is an illiquid-assets floor.

## What the PSX brochure's six Shariah criteria do not contain
The brochure dated 2026-06-03 lists six Shariah screening criteria (business, interest-bearing debt, non-compliant investments, non-compliant income, illiquid assets, and net liquid assets per share against price). None of the six is a receivables-and-cash ratio.

## usccb-sri: read in full, NOT built (see criteria/pending/README.md and TODO row 2)
- USCCB, Socially Responsible Investment Guidelines, November 2021 (28 pages): https://www.usccb.org/resources/Socially%20Responsible%20Investment%20Guidelines%202021%20(003).pdf
  sha256 of the PDF as served: d5bafd915df74e7fb80ec3bc96ec7f847f2b7777fd9cdcef2be046a92403f670
- USCCB's Financial Reporting page, read as the publisher's list of editions (it links this one guidelines document, "Socially Responsible Investment Guidelines 2021", and none later): https://www.usccb.org/about/financial-reporting
- The guidelines pages on usccb.org answered 403 on 2026-11-15 (not reached then; not tried again).

## The ethics scaffolds' menus (ethics-sfr, ethics-defence, ethics-insurance, ethics-banking, ethics-weapons)
- Senate Banking Committee, one-page summary of the 21st Century ROAD to Housing Act (1 page): https://www.banking.senate.gov/imo/media/doc/road_lii.pdf
  sha256: b5685195ec77405e80a9bde362dded3631d117bfd3300dd6c130f2e4fe27c4ba
- MSCI Screened Indexes Methodology, February 2026 (19 pages): https://www.msci.com/indexes/documents/methodology/2_MSCI_Screened_Indexes_Methodology_20260217.pdf
  sha256: 314a0609dbe53aa8be22c12a2d2a04640460ba6279fac56ba1830385c6dc03ed
- FTSE Yasaar Ground Rules v4.6 (listed above) supplies the 5% sector list that the defence, insurance and banking menus quote.
- NOT REACHED on 2026-12-21: GAO-26-108675 (https://www.gao.gov/assets/gao-26-108675.pdf, 403 and GAO-24-106643's product page, 403); the Ministry of Finance's interim ethical guidelines for the GPFG (https://www.regjeringen.no/en/documents/interim-ethical-guidelines-for-the-government-pension-fund-global/id3138527/, 403); MSCI Islamic (reCAPTCHA, listed above). Nothing was read from them; `gpfg-ethics` is not built.

## What the ethical packages do not contain
Each sentence below is the basis of the `—` blocks of the package it names.
usccb-sri carries no ratio test, no purification, no drift rule and no conduct rule: its text states exclusions by activity only.
ethics-sfr carries no ratio test, no purification, no drift rule and no conduct rule: its one test is a count of single-family homes.
ethics-defence carries no ratio test, no purification, no drift rule and no conduct rule: its one test is a revenue share.
ethics-insurance carries no ratio test, no purification, no drift rule and no conduct rule: its one test is a business activity.
ethics-banking carries no ratio test, no purification, no drift rule and no conduct rule: its one test is a business activity.
ethics-weapons carries no ratio test, no purification, no drift rule and no conduct rule: its tests are by activity.

## Group A, read 2026-12-21 (public TODO row 1, a second session)

### ftse-idealratings
- FTSE IdealRatings Islamic Index Series, Ground Rules, v1.7, July 2026 (14 pages): https://www.lseg.com/content/dam/ftse-russell/en_us/documents/ground-rules/ftse-idealratings-islamic-index-series-ground-rules.pdf
  sha256 of the PDF as served: 115b12023d6599242faeecc282a86da23ce1baf6289d9a92d1735d19f4e0409b
- FTSE IdealRatings Islamic Indices Screening, v1.4, March 2026 (9 pages): https://www.lseg.com/content/dam/ftse-russell/en_us/documents/policy-documents/ftse-idealratings-islamic-indexes-screening-guide.pdf
  sha256: 50f8f1756c89e0be9090ee5e87354494eb9ebec7572bd5df4852c91f2fe962e3

### fr-idealratings
- FR IdealRatings Islamic Indices, Index Methodology, v1.1, March 2024 (9 pages): https://www.lseg.com/content/dam/ftse-russell/en_us/documents/methodology/idealratings-islamic-indices-methodology.pdf
  sha256: 34d2bc0f8281f24f6db618ec8e9f1f714d3266de8409d5820ee3de6c7f8706a8
- FR IdealRatings Islamic Indices, Shariah mandate screening criteria factsheet, "as on April 2024" (2 pages): https://www.lseg.com/content/dam/ftse-russell/en_us/documents/factsheets/idealratings-islamic-indices-shariah-screening-criteria-fact-sheet.pdf
  sha256: cb0259f6f3ae0c211bce1e6fc1fa4072de87fb4b35dd472f39c86b560ce79001

### sc-malaysia-sac
- Securities Commission Malaysia, Shariah-Compliant Securities Screening Methodology (a web page with no edition date; the text as served 2026-12-21, sha256 of its visible text 938ea553de108ec607f4bfd1e0397b110fdaf3d0202ddc0fd5932c38441dbab0 is recorded in each citation): https://www.sc.com.my/development/icm/shariah-compliant-securities/shariah-compliant-securities-screening-methodology
- Shariah Advisory Council, resolutions of the 288th (2025-02-24) and 296th (2025-11-13) meetings, revision of the business activity benchmark (6 pages): https://www.sc.com.my/api/documentms/download.ashx?id=9043d9d8-5ecf-400f-86ea-d4f5d22edae9
  sha256: 5810cac3e289954bd06616b9e71697af7fc941db721cc74e0302337c27f1f471

### ojk-des, s-and-p-shariah, djim: NOT REACHED
- OJK, POJK 8/2025 (Indonesian and English texts), PADK 40/PADK.04/2025 and OJK's two regulation pages (the four URLs DESIGN.md §3.3 lists as ojk-id, ojk-en, ojk-padk40 and ojk-page, all under https://ojk.go.id): each answered "Request Rejected. The requested URL was rejected" (a web-application-firewall block) on 2026-12-21. Nothing was read; no package is built.
- S&P Dow Jones Indices, the S&P Shariah Indices and DJIM methodology PDFs and the two 2026-08-20 announcements (https://www.spglobal.com/spdji/en/documents/methodologies/methodology-sp-shariah-indices.pdf, https://www.spglobal.com/spdji/en/documents/methodologies/methodology-dj-islamic-market-indices.pdf and the two announcement PDFs under https://www.spglobal.com/spdji/en/documents/indexnews/announcements/): each answered HTTP 403 with an error page on 2026-12-21. Nothing was read; no package is built.

## What the FTSE IdealRatings Ground Rules' financial screens do not contain
FTSE IdealRatings Ground Rules v1.7, rule 4.4, lists five financial screens: conventional debt, cash and short-term interest-bearing securities, non-permissible income, no fixed-income preferred shares and no trust units. None of the five is a receivables-and-cash ratio, and none is an illiquid-assets floor.

## What the FR IdealRatings methodology's financial screens do not contain
FR IdealRatings methodology v1.1, rule 5.1.2, lists three financial screens: interest-bearing debt, cash, deposits and interest-bearing investments, and cash, deposits and receivables over total assets. None of the three is an illiquid-assets floor.

## What the Securities Commission Malaysia's methodology page does not contain
The page's financial ratio benchmarks are two: cash over total assets and debt over total assets. Neither is a receivables-and-cash ratio, and neither is an illiquid-assets floor.
