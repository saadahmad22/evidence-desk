# ftse-yasaar@0.1.0: citation verification

Run 2026-12-21 from the template root.

## Online: `python3 scripts/verify_citations.py criteria/sets/ftse-yasaar/0.1.0/citations.json`

Exit **0**.

```
FTSEY-C1 ftsey        VERIFIED    2/2   https://www.lseg.com/content/dam/ftse-russell/en_us/documents/ground-rules/ftse-yasaar-global-equity-shariah-index-series-ground-rules.pdf
FTSEY-C2 ftsey        VERIFIED    3/3   https://www.lseg.com/content/dam/ftse-russell/en_us/documents/ground-rules/ftse-yasaar-global-equity-shariah-index-series-ground-rules.pdf
FTSEY-C3 ftsey        VERIFIED    3/3   https://www.lseg.com/content/dam/ftse-russell/en_us/documents/ground-rules/ftse-yasaar-global-equity-shariah-index-series-ground-rules.pdf
FTSEY-C4 ftsey        VERIFIED    4/4   https://www.lseg.com/content/dam/ftse-russell/en_us/documents/ground-rules/ftse-yasaar-global-equity-shariah-index-series-ground-rules.pdf
FTSEY-C5 ftsey        VERIFIED    7/7   https://www.lseg.com/content/dam/ftse-russell/en_us/documents/ground-rules/ftse-yasaar-global-equity-shariah-index-series-ground-rules.pdf
FTSEY-C6 ftsey        VERIFIED    3/3   https://www.lseg.com/content/dam/ftse-russell/en_us/documents/ground-rules/ftse-yasaar-global-equity-shariah-index-series-ground-rules.pdf
FTSEY-C7 ftsey        VERIFIED    6/6   https://www.lseg.com/content/dam/ftse-russell/en_us/documents/ground-rules/ftse-yasaar-global-equity-shariah-index-series-ground-rules.pdf
FTSEY-C8 ftsey        VERIFIED    6/6   https://www.lseg.com/content/dam/ftse-russell/en_us/documents/ground-rules/ftse-yasaar-global-equity-shariah-index-series-ground-rules.pdf
FTSEY-C9 ftsey        VERIFIED    2/2   https://www.lseg.com/content/dam/ftse-russell/en_us/documents/ground-rules/ftse-yasaar-global-equity-shariah-index-series-ground-rules.pdf
FTSEY-C10 ftsey        VERIFIED    2/2   https://www.lseg.com/content/dam/ftse-russell/en_us/documents/ground-rules/ftse-yasaar-global-equity-shariah-index-series-ground-rules.pdf
FTSEY-C11 ftsey        VERIFIED    1/1   https://www.lseg.com/content/dam/ftse-russell/en_us/documents/ground-rules/ftse-yasaar-global-equity-shariah-index-series-ground-rules.pdf
FTSEY-C12 ftsey        VERIFIED    4/4   https://www.lseg.com/content/dam/ftse-russell/en_us/documents/ground-rules/ftse-yasaar-global-equity-shariah-index-series-ground-rules.pdf
FTSEY-C13 ftsey        VERIFIED    5/5   https://www.lseg.com/content/dam/ftse-russell/en_us/documents/ground-rules/ftse-yasaar-global-equity-shariah-index-series-ground-rules.pdf
FTSEY-C14 ftsey        VERIFIED    2/2   https://www.lseg.com/content/dam/ftse-russell/en_us/documents/other/ftse-global-equity-shariah-index-series-fatwa.pdf
FTSEY-C15 ftsey        VERIFIED    4/4   https://www.lseg.com/content/dam/ftse-russell/en_us/documents/other/ftse-global-equity-shariah-index-series-fatwa.pdf
FTSEY-C16 ftsey        VERIFIED    2/2   https://www.lseg.com/content/dam/ftse-russell/en_us/documents/other/ftse-global-equity-shariah-index-series-fatwa.pdf
FTSEY-C17 ftsey        VERIFIED    3/3   https://www.lseg.com/content/dam/ftse-russell/en_us/documents/other/ftse-global-equity-shariah-index-series-fatwa.pdf
FTSEY-C18 ftsey        VERIFIED    1/1   https://www.lseg.com/content/dam/ftse-russell/en_us/documents/other/ftse-global-equity-shariah-index-series-fatwa.pdf
FTSEY-C19 ftsey        VERIFIED    2/2   https://www.lseg.com/content/dam/ftse-russell/en_us/documents/other/ftse-global-equity-shariah-index-series-fatwa.pdf
SUMMARY 19 citations | VERIFIED 19 | distinct URLs 2
EXIT 0: every citation VERIFIED
```

## Offline

`python3 criteria/check_package.py criteria/sets/ftse-yasaar/0.1.0/` passes: every publisher-page citation carries its fetch date and the sha256 of the page text, and every value is quoted or typed.
