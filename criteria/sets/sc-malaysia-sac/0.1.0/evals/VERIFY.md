# sc-malaysia-sac@0.1.0: citation verification

Run 2026-12-22 from the template root.

## Online: `python3 scripts/verify_citations.py criteria/sets/sc-malaysia-sac/0.1.0/citations.json`

Exit **0**.

```
SCMY-C1 scmy         VERIFIED    8/8   https://www.sc.com.my/development/icm/shariah-compliant-securities/shariah-compliant-securities-screening-methodology
SCMY-C2 scmy         VERIFIED    5/6   https://www.sc.com.my/development/icm/shariah-compliant-securities/shariah-compliant-securities-screening-methodology
SCMY-C3 scmy         VERIFIED    5/5   https://www.sc.com.my/development/icm/shariah-compliant-securities/shariah-compliant-securities-screening-methodology
SCMY-C4 scmy         VERIFIED    9/9   https://www.sc.com.my/development/icm/shariah-compliant-securities/shariah-compliant-securities-screening-methodology
SCMY-C5 scmy         VERIFIED    22/22  https://www.sc.com.my/development/icm/shariah-compliant-securities/shariah-compliant-securities-screening-methodology
SCMY-C6 scmy         VERIFIED    7/7   https://www.sc.com.my/development/icm/shariah-compliant-securities/shariah-compliant-securities-screening-methodology
SCMY-C7 scmy         VERIFIED    4/4   https://www.sc.com.my/development/icm/shariah-compliant-securities/shariah-compliant-securities-screening-methodology
SCMY-C8 scmy         VERIFIED    7/7   https://www.sc.com.my/development/icm/shariah-compliant-securities/shariah-compliant-securities-screening-methodology
SCMY-C9 scmy         VERIFIED    7/7   https://www.sc.com.my/development/icm/shariah-compliant-securities/shariah-compliant-securities-screening-methodology
SCMY-C10 scmy         VERIFIED    1/1   https://www.sc.com.my/development/icm/shariah-compliant-securities/shariah-compliant-securities-screening-methodology
SCMY-C11 scmy         VERIFIED    5/5   https://www.sc.com.my/development/icm/shariah-compliant-securities/shariah-compliant-securities-screening-methodology
SCMY-C12 scmy         VERIFIED    5/5   https://www.sc.com.my/api/documentms/download.ashx?id=9043d9d8-5ecf-400f-86ea-d4f5d22edae9
SCMY-C13 scmy         VERIFIED    6/6   https://www.sc.com.my/api/documentms/download.ashx?id=9043d9d8-5ecf-400f-86ea-d4f5d22edae9
SCMY-C14 scmy         VERIFIED    1/1   https://www.sc.com.my/api/documentms/download.ashx?id=9043d9d8-5ecf-400f-86ea-d4f5d22edae9
SCMY-C15 scmy         VERIFIED    0/1   https://www.sc.com.my/development/icm/shariah-compliant-securities/shariah-compliant-securities-screening-methodology
SUMMARY 15 citations | VERIFIED 15 | distinct URLs 2
EXIT 0: every citation VERIFIED
```

## Offline

`python3 criteria/check_package.py criteria/sets/sc-malaysia-sac/0.1.0/` passes: every publisher-page citation carries its fetch date and the sha256 of the page text, and every value is quoted or typed.
