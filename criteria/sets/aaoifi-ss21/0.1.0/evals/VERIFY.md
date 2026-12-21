# aaoifi-ss21@0.1.0: citation verification

Run 2026-11-15 from the template root. No page refused the fetch: nothing was not reached.

## Online: `python3 scripts/verify_citations.py criteria/sets/aaoifi-ss21/0.1.0/citations.json`

Exit **0**. Not-reached URLs: none.

```
AAOIFI-C1 aaoifi       VERIFIED    1/1   https://aaoifi.com/wp-content/uploads/2020/08/SS-21-Financial-Paper-Shares-and-Bonds.pdf
AAOIFI-C2 aaoifi       VERIFIED    1/1   https://aaoifi.com/wp-content/uploads/2020/08/SS-21-Financial-Paper-Shares-and-Bonds.pdf
AAOIFI-C3 aaoifi       VERIFIED    2/2   https://aaoifi.com/wp-content/uploads/2020/08/SS-21-Financial-Paper-Shares-and-Bonds.pdf
AAOIFI-C4 aaoifi       VERIFIED    1/1   https://aaoifi.com/wp-content/uploads/2020/08/SS-21-Financial-Paper-Shares-and-Bonds.pdf
AAOIFI-C5 aaoifi       VERIFIED    1/1   https://aaoifi.com/wp-content/uploads/2020/08/SS-21-Financial-Paper-Shares-and-Bonds.pdf
AAOIFI-C6 aaoifi       VERIFIED    1/1   https://aaoifi.com/wp-content/uploads/2020/08/SS-21-Financial-Paper-Shares-and-Bonds.pdf
AAOIFI-C7 aaoifi       VERIFIED    6/6   https://aaoifi.com/wp-content/uploads/2020/08/SS-21-Financial-Paper-Shares-and-Bonds.pdf
AAOIFI-C8 aaoifi       VERIFIED    1/1   https://aaoifi.com/wp-content/uploads/2020/08/SS-21-Financial-Paper-Shares-and-Bonds.pdf
AAOIFI-C9 aaoifi       VERIFIED    6/6   https://aaoifi.com/wp-content/uploads/2020/08/SS-21-Financial-Paper-Shares-and-Bonds.pdf
AAOIFI-C10 aaoifi       VERIFIED    13/13  https://aaoifi.com/wp-content/uploads/2020/08/SS-21-Financial-Paper-Shares-and-Bonds.pdf
AAOIFI-C11 aaoifi       VERIFIED    12/12  https://aaoifi.com/wp-content/uploads/2020/08/SS-21-Financial-Paper-Shares-and-Bonds.pdf
AAOIFI-C12 aaoifi       VERIFIED    14/14  https://aaoifi.com/wp-content/uploads/2020/08/SS-21-Financial-Paper-Shares-and-Bonds.pdf
AAOIFI-C13 aaoifi       VERIFIED    17/17  https://aaoifi.com/wp-content/uploads/2020/08/SS-21-Financial-Paper-Shares-and-Bonds.pdf
AAOIFI-C14 aaoifi       VERIFIED    30/30  https://aaoifi.com/wp-content/uploads/2020/08/SS-21-Financial-Paper-Shares-and-Bonds.pdf
AAOIFI-C15 aaoifi       VERIFIED    5/5   https://aaoifi.com/wp-content/uploads/2020/08/SS-21-Financial-Paper-Shares-and-Bonds.pdf
SUMMARY 15 citations | VERIFIED 15 | distinct URLs 1
EXIT 0: every citation VERIFIED
```

## Offline: each quote verbatim in the REFERENCE file that cites it

`python3 criteria/check_package.py criteria/sets/aaoifi-ss21/0.1.0/` (rule `quotes`: verify_citations.verdict on the named REFERENCE file's text, every segment on whole words and in order; and the URL is one the REFERENCE files cite): AAOIFI-C1..C9 (REFERENCE references): 9 of 9 VERIFIED in their REFERENCE files, exit 0.

## A REFERENCE quote that did not verify (first run, 2026-11-15)

The first online run held a tenth citation, `AAOIFI-C10`: *"given away as charity without expectation of reward"*, which
`REFERENCE/fcna_ruleset_2026-09-02.md` §2.1 (the Recipient row) gives as AAOIFI's. It was verbatim in that REFERENCE file
(offline proof VERIFIED) but **NOT-FOUND** in the SS-21 PDF as served (0/1 windows), so that run exited **1**. REFERENCE also
places the words "charity without expectation of reward" inside FCNA's own restatement of AAOIFI (fcna_ruleset §1.3, item
2(c)), so the phrase may be FCNA's paraphrase rather than SS-21's text; which it is was not established. It was removed: B5's `recipient` partial is dropped and B5's `searched` records why. No other quote was changed, and
the PDF's text was not used to find a replacement (values come only from quotes already in REFERENCE). The REFERENCE file is
left as written; a correction note there is a separate change for a human.

## B1-B4 from the publisher's PDF (2026-11-15, a follow-up)

B1, B2, B3 and B4 are now `defined`, from SS-21 3/4 (the conditions of the exemption), 3/4/2, 3/4/3, 3/4/4 and 3/19, and
the basis section's sentence on bonds (`AAOIFI-C10`..`AAOIFI-C15`). Each is quoted exactly from the page text
`verify_citations.page_text` returned for the source URL (pdftotext, lower-cased); none was copied from another text. Their
`reference` is that URL, the publisher's own PDF, which REFERENCE cites but does not quote at these sentences, and each carries
`fetched` (the date, and the sha256 of the page text). Offline, `check_package.py` checks that shape; online,
`python3 criteria/check_package.py --online criteria/sets/aaoifi-ss21/0.1.0/` re-fetched the page, found the same sha256, and
found every quote VERIFIED: exit 0. The online run above (15 of 15 VERIFIED) is the proof for these six.
