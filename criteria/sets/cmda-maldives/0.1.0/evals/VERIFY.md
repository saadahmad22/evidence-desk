# cmda-maldives@0.1.0: citation verification

Run 2026-12-21 from the template root.

## Online: `python3 scripts/verify_citations.py criteria/sets/cmda-maldives/0.1.0/citations.json`

Exit **0**.

```
CMDA-C1 publisher    VERIFIED    5/5   https://cmda.gov.mv/storage/uploads/BkoMXzqd/dlovhqad.pdf
CMDA-C2 publisher    VERIFIED    2/2   https://cmda.gov.mv/storage/uploads/BkoMXzqd/dlovhqad.pdf
CMDA-C3 publisher    VERIFIED    6/6   https://cmda.gov.mv/storage/uploads/BkoMXzqd/dlovhqad.pdf
CMDA-C4 publisher    VERIFIED    5/5   https://cmda.gov.mv/storage/uploads/BkoMXzqd/dlovhqad.pdf
CMDA-C5 publisher    VERIFIED    1/1   https://cmda.gov.mv/storage/uploads/BkoMXzqd/dlovhqad.pdf
CMDA-C6 publisher    VERIFIED    1/1   https://cmda.gov.mv/storage/uploads/BkoMXzqd/dlovhqad.pdf
CMDA-C7 publisher    VERIFIED    2/2   https://cmda.gov.mv/storage/uploads/BkoMXzqd/dlovhqad.pdf
CMDA-C8 publisher    VERIFIED    3/3   https://cmda.gov.mv/storage/uploads/BkoMXzqd/dlovhqad.pdf
CMDA-C9 publisher    VERIFIED    8/9   https://cmda.gov.mv/storage/uploads/BkoMXzqd/dlovhqad.pdf
CMDA-C10 publisher    VERIFIED    8/8   https://cmda.gov.mv/storage/uploads/BkoMXzqd/dlovhqad.pdf
CMDA-C11 publisher    VERIFIED    8/8   https://cmda.gov.mv/storage/uploads/BkoMXzqd/dlovhqad.pdf
CMDA-C12 publisher    VERIFIED    5/5   https://cmda.gov.mv/storage/uploads/BkoMXzqd/dlovhqad.pdf
CMDA-C13 publisher    VERIFIED    4/4   https://cmda.gov.mv/storage/uploads/BkoMXzqd/dlovhqad.pdf
CMDA-C14 publisher    VERIFIED    1/1   https://cmda.gov.mv/storage/uploads/BkoMXzqd/dlovhqad.pdf
CMDA-C15 publisher    VERIFIED    9/9   https://cmda.gov.mv/storage/uploads/BkoMXzqd/dlovhqad.pdf
CMDA-C16 publisher    VERIFIED    4/4   https://cmda.gov.mv/storage/uploads/BkoMXzqd/dlovhqad.pdf
CMDA-C17 publisher    VERIFIED    4/4   https://cmda.gov.mv/storage/uploads/BkoMXzqd/dlovhqad.pdf
CMDA-C18 publisher    VERIFIED    1/1   https://cmda.gov.mv/storage/uploads/BkoMXzqd/dlovhqad.pdf
CMDA-C19 publisher    VERIFIED    1/1   https://cmda.gov.mv/storage/uploads/BkoMXzqd/dlovhqad.pdf
CMDA-C20 publisher    VERIFIED    1/1   https://cmda.gov.mv/storage/uploads/BkoMXzqd/dlovhqad.pdf
CMDA-C21 publisher    VERIFIED    3/3   https://cmda.gov.mv/storage/uploads/BkoMXzqd/dlovhqad.pdf
CMDA-C22 publisher    VERIFIED    1/3   https://cmda.gov.mv/storage/uploads/BkoMXzqd/dlovhqad.pdf
CMDA-C23 publisher    VERIFIED    2/2   https://cmda.gov.mv/storage/uploads/BkoMXzqd/dlovhqad.pdf
CMDA-C24 publisher    VERIFIED    3/3   https://cmda.gov.mv/storage/uploads/BkoMXzqd/dlovhqad.pdf
CMDA-C25 publisher    VERIFIED    5/5   https://cmda.gov.mv/storage/uploads/BkoMXzqd/dlovhqad.pdf
SUMMARY 25 citations | VERIFIED 25 | distinct URLs 1
EXIT 0: every citation VERIFIED
```

## Offline

`python3 criteria/check_package.py criteria/sets/cmda-maldives/0.1.0/` passes: every publisher-page citation carries its fetch date and the sha256 of the page text, and every value is quoted or typed.
