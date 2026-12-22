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
