# dic-screen@0.1.0: citation verification

Run 2026-11-15 from the template root; re-run 2026-11-16 after DIC-C20 to DIC-C23 (fatwas 29 and 68, B5 a fund held) were added. No page refused the fetch: nothing was not reached.

## Online: `python3 scripts/verify_citations.py criteria/sets/dic-screen/0.1.0/citations.json`

Exit **0**. Not-reached URLs: none.

```
DIC-C1 dic          VERIFIED    4/4   https://daruliftaa.us/fatwa/1339/
DIC-C2 dic          VERIFIED    3/3   https://daruliftaa.us/fatwa/1630/
DIC-C3 dic          VERIFIED    3/3   https://daruliftaa.us/fatwa/1339/
DIC-C4 dic          VERIFIED    2/2   https://daruliftaa.us/fatwa/932/
DIC-C5 dic          VERIFIED    4/4   https://daruliftaa.us/fatwa/179/
DIC-C6 dic          VERIFIED    12/12  https://daruliftaa.us/fatwa/1103/
DIC-C7 dic          VERIFIED    6/6   https://daruliftaa.us/fatwa/1732/
DIC-C8 dic          VERIFIED    2/2   https://daruliftaa.us/fatwa/389/
DIC-C9 dic          VERIFIED    8/8   https://daruliftaa.us/fatwa/1104/
DIC-C10 dic          VERIFIED    4/4   https://daruliftaa.us/fatwa/245/
DIC-C11 dic          VERIFIED    14/14  https://daruliftaa.us/fatwa/1630/
DIC-C12 dic          VERIFIED    4/4   https://daruliftaa.us/fatwa/1201/
DIC-C13 dic          VERIFIED    13/15  https://daruliftaa.us/fatwa/1049/
DIC-C14 dic          VERIFIED    5/5   https://daruliftaa.us/fatwa/1041/
DIC-C15 dic          VERIFIED    12/12  https://daruliftaa.us/fatwa/1810/
DIC-C16 dic          VERIFIED    8/8   https://daruliftaa.us/fatwa/909/
DIC-C17 dic          VERIFIED    2/2   https://daruliftaa.us/fatwa/1753/
DIC-C18 dic          VERIFIED    7/9   https://daruliftaa.us/fatwa/1449/
DIC-C19 dic          VERIFIED    2/2   https://daruliftaa.us/fatwa/192/
DIC-C20 dic          VERIFIED    5/5   https://daruliftaa.us/fatwa/29/
DIC-C21 dic          VERIFIED    8/8   https://daruliftaa.us/fatwa/29/
DIC-C22 dic          VERIFIED    11/11  https://daruliftaa.us/fatwa/68/
DIC-C23 dic          VERIFIED    9/9   https://daruliftaa.us/fatwa/68/
SUMMARY 23 citations | VERIFIED 23 | distinct URLs 19
EXIT 0: every citation VERIFIED
```

## Offline: each quote verbatim in the REFERENCE file that cites it

`python3 criteria/check_package.py criteria/sets/dic-screen/0.1.0/` (rule `quotes`: verify_citations.verdict on the named REFERENCE file's text, every segment on whole words and in order; and the URL is one the REFERENCE files cite): 23 of 23 quotes VERIFIED, exit 0.
