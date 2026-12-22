# fr-idealratings@0.1.0: citation verification

Run 2026-12-22 from the template root.

## Online: `python3 scripts/verify_citations.py criteria/sets/fr-idealratings/0.1.0/citations.json`

Exit **0**.

```
FRIR-C1 frir         VERIFIED    4/4   https://www.lseg.com/content/dam/ftse-russell/en_us/documents/methodology/idealratings-islamic-indices-methodology.pdf
FRIR-C2 frir         VERIFIED    5/5   https://www.lseg.com/content/dam/ftse-russell/en_us/documents/methodology/idealratings-islamic-indices-methodology.pdf
FRIR-C3 frir         VERIFIED    3/3   https://www.lseg.com/content/dam/ftse-russell/en_us/documents/methodology/idealratings-islamic-indices-methodology.pdf
FRIR-C4 frir         VERIFIED    12/14  https://www.lseg.com/content/dam/ftse-russell/en_us/documents/methodology/idealratings-islamic-indices-methodology.pdf
FRIR-C5 frir         VERIFIED    7/8   https://www.lseg.com/content/dam/ftse-russell/en_us/documents/methodology/idealratings-islamic-indices-methodology.pdf
FRIR-C6 frir         VERIFIED    1/1   https://www.lseg.com/content/dam/ftse-russell/en_us/documents/methodology/idealratings-islamic-indices-methodology.pdf
FRIR-C7 frir         VERIFIED    7/7   https://www.lseg.com/content/dam/ftse-russell/en_us/documents/methodology/idealratings-islamic-indices-methodology.pdf
FRIR-C8 frir         VERIFIED    1/1   https://www.lseg.com/content/dam/ftse-russell/en_us/documents/methodology/idealratings-islamic-indices-methodology.pdf
FRIR-C9 frir         VERIFIED    4/4   https://www.lseg.com/content/dam/ftse-russell/en_us/documents/factsheets/idealratings-islamic-indices-shariah-screening-criteria-fact-sheet.pdf
FRIR-C10 frir         VERIFIED    3/3   https://www.lseg.com/content/dam/ftse-russell/en_us/documents/factsheets/idealratings-islamic-indices-shariah-screening-criteria-fact-sheet.pdf
FRIR-C11 frir         VERIFIED    1/1   https://www.lseg.com/content/dam/ftse-russell/en_us/documents/factsheets/idealratings-islamic-indices-shariah-screening-criteria-fact-sheet.pdf
SUMMARY 11 citations | VERIFIED 11 | distinct URLs 2
EXIT 0: every citation VERIFIED
```

## Offline

`python3 criteria/check_package.py criteria/sets/fr-idealratings/0.1.0/` passes: every publisher-page citation carries its fetch date and the sha256 of the page text, and every value is quoted or typed.
