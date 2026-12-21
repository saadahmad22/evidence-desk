# fcna@0.1.0: citation verification

Run 2026-11-15 from the template root. No page refused the fetch: nothing was not reached.

## Online: `python3 scripts/verify_citations.py criteria/sets/fcna/0.1.0/citations.json`

Exit **0**. Not-reached URLs: none.

```
FCNA-C1 fcna         VERIFIED    4/4   https://fiqhcouncil.org/investing-in-stocks/
FCNA-C2 fcna         VERIFIED    4/4   https://fiqhcouncil.org/investing-in-stocks/
FCNA-C3 fcna         VERIFIED    6/6   https://fiqhcouncil.org/investing-in-stocks/
FCNA-C4 fcna         VERIFIED    7/7   https://fiqhcouncil.org/investing-in-stocks/
FCNA-C5 fcna         VERIFIED    3/3   https://fiqhcouncil.org/investing-in-stocks/
FCNA-C6 fcna         VERIFIED    8/8   https://fiqhcouncil.org/investing-in-stocks/
FCNA-C7 fcna         VERIFIED    11/11  https://fiqhcouncil.org/investing-in-stocks/
FCNA-C8 fcna         VERIFIED    4/4   https://fiqhcouncil.org/investing-in-stocks/
FCNA-C9 fcna         VERIFIED    3/3   https://fiqhcouncil.org/investing-in-stocks/
FCNA-C10 fcna         VERIFIED    5/5   https://fiqhcouncil.org/investing-in-stocks/
FCNA-C11 fcna         VERIFIED    9/9   https://fiqhcouncil.org/investing-in-stocks/
FCNA-C12 fcna         VERIFIED    7/7   https://fiqhcouncil.org/investing-in-stocks/
SUMMARY 12 citations | VERIFIED 12 | distinct URLs 1
EXIT 0: every citation VERIFIED
```

## Offline: each quote verbatim in the REFERENCE file that cites it

`python3 criteria/check_package.py criteria/sets/fcna/0.1.0/` (rule `quotes`: verify_citations.verdict on the named REFERENCE file's text, every segment on whole words and in order; and the URL is one the REFERENCE files cite): 12 of 12 quotes VERIFIED, exit 0.
