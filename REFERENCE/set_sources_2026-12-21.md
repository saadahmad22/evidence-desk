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
- URLs tried on 2026-12-21, in full, one per line (each from DESIGN.md §3.3's link list, by that name):
  - ojk-id: https://ojk.go.id/id/regulasi/Documents/Pages/POJK-8-Tahun-2025-Penerbitan-Daftar-Efek-Syariah-dan-Daftar-Efek-Syariah-Luar-Negeri/POJK%208%20Tahun%202025%20Penerbitan%20Daftar%20Efek%20Syariah%20dan%20Daftar%20Efek%20Syariah%20Luar%20Negeri.pdf
  - ojk-en: https://www.ojk.go.id/en/regulasi/Documents/Pages/POJK-8-2025/POJK%208%202025%20The%20Issuance%20of%20the%20Sharia%20Securities%20List%20and%20the%20Foreign%20Sharia%20Securities%20List.pdf
  - ojk-padk40: https://ojk.go.id/id/regulasi/Documents/Pages/PADK-40-PADK04-2025-Pedoman-Penyampaian-Informasi-oleh-Emiten-atau-Perusahaan-Publik-dalam-rangka-Penyusunan-DES/PADK%2040-PADK04-2025%20Pedoman%20Penyampaian%20Informasi%20oleh%20Emiten%20atau%20Perusahaan%20Publik%20dalam%20rangka%20Penyusunan%20DES%20dan%20Pedoman%20Bagi%20Pihak%20Penerbitan%20DES.pdf
  - ojk-page: https://ojk.go.id/id/regulasi/Pages/POJK-8-Tahun-2025-Penerbitan-Daftar-Efek-Syariah-dan-Daftar-Efek-Syariah-Luar-Negeri.aspx
  - sp-live: https://www.spglobal.com/spdji/en/documents/methodologies/methodology-sp-shariah-indices.pdf
  - djim-live: https://www.spglobal.com/spdji/en/documents/methodologies/methodology-dj-islamic-market-indices.pdf
  - spsh-a: https://www.spglobal.com/spdji/en/documents/indexnews/announcements/20260820-1484595/1484595_sp-shariah-indices-update-20260820.pdf
  - djim-a: https://www.spglobal.com/spdji/en/documents/indexnews/announcements/20260820-1484596/1484596_djim-indices-update-20260820.pdf

## What the FTSE IdealRatings Ground Rules' financial screens do not contain
FTSE IdealRatings Ground Rules v1.7, rule 4.4, lists five financial screens: conventional debt, cash and short-term interest-bearing securities, non-permissible income, no fixed-income preferred shares and no trust units. None of the five is a receivables-and-cash ratio, and none is an illiquid-assets floor.

## What the FR IdealRatings methodology's financial screens do not contain
FR IdealRatings methodology v1.1, rule 5.1.2, lists three financial screens: interest-bearing debt, cash, deposits and interest-bearing investments, and cash, deposits and receivables over total assets. None of the three is an illiquid-assets floor.

## What the Securities Commission Malaysia's methodology page does not contain
The page's financial ratio benchmarks are two: cash over total assets and debt over total assets. Neither is a receivables-and-cash ratio, and neither is an illiquid-assets floor.

## tkbb-shares
Read in full or in part 2026-12-21 from the saved copies; the Standard (Turkish and TKBB English), the Guide, the purification guide, decision No. 49, KAFIF, the BIST rule set and the BDDK communique.
- tkbb-std: https://tkbb.org.tr/upload/Pay%20Senedi%20I%CC%87hrac%C4%B1%20ve%20Al%C4%B1m-Sat%C4%B1m%C4%B1%20Standard%C4%B1.pdf
  sha256 as served: a9966496eb3926b5fd26931892dffc500bb9930e9c0d30d6f64a9f47c5f1f7a2
- tkbb-std-en: https://tkbb.org.tr/upload/1738827566_96542b45441888ede8fc.pdf
  sha256 as served: ba9f1d05ae32c7d2a34fce0e83841032cd0b4109dac633fc618be0dc4c9f3781
- tkbb-guide: https://tkbb.org.tr/upload/KATILIM%20FI%CC%87NANS%20I%CC%87LKELERI%CC%87NE%20UYGUN%20FAALI%CC%87YET%20GO%CC%88STEREN%20S%CC%A7I%CC%87RKETLERI%CC%87N%20BELI%CC%87RLENMESI%CC%87NDE%20ESAS%20ALINACAK%20REHBER.pdf
  sha256 as served: fcf391d329f5bcee5730ff03e3ab5008ff47eec61b7474942f62c3ee96e6bc6e
- tkbb-purif: https://tkbb.org.tr/upload/Pay-Senetlerine-Ait-Mahzurlu-Kazanclar%C4%B1-Ar%C4%B1nd%C4%B1rmaya-iliskin-Uygulama-Rehberinin-13.07.2023-Tarihli-Gu%CC%88ncel-Hal.pdf
  sha256 as served: eaec00f23aeb01147a0fc145709a0385fc312efccd444250071599d98994650c
- tkbb-stds: https://tkbb.org.tr/merkezi-danisma-komitesi/standartlar
  sha256 as served: 5c9cafb8d2564548b56d9ed59f63cdd013ff712c9a0ad8d43be74279a32a3aee
- tkbb-guides: https://tkbb.org.tr/merkezi-danisma-komitesi/rehberler
  sha256 as served: ce60a18776563fe2b1e5171b2f267cdf93a2d69b71a8db1a20f56c09fe7d7b3b
- tkbb-k49: https://tkbb.org.tr/merkezi-danisma-komitesi/kararlar/Global_Endeks_Degerlendirmeleri_Hk
  sha256 as served: 3c4e15d26f5cd5f8e0cf6c46992117c231385b8bbc1ea1f7489352b99f8e0479
- tkbb-yonerge: https://tkbb.org.tr/upload/2355911300-yonerge.pdf
  sha256 as served: a1f99b1720318e18f21be0d767e39864e485d27bc979f4a29d2998b6d730f961
- bddk-teblig: https://www.resmigazete.gov.tr/eskiler/2025/12/20251219-25.htm
  sha256 as served: 0e7e93d44338369a0e192d842c2d4db310b80eac299c814d48787af148e7aa0b
- bist-ks: https://www.borsaistanbul.com/files/bist-pd-agirlikli-pay-endeksleri-ks-tr-2026-ekim-temiz.pdf
  sha256 as served: ccc6f566b1d444d1607e3c9b623efad56017a8761fe07d2c15ba0652d4e5cc0d
- bist-ks-page: https://www.borsaistanbul.com/bist-endeksleri/kural-setleri-ve-degisiklikleri
  sha256 as served: d996f19e8591d79409a6d382eca69ad9afada8546833df8e95d1dddc32aeca9b
- kafif: https://www.borsaistanbul.com/files/katilim-finans-ilkeleri-bilgi-formu.pdf
  sha256 as served: d23452637870af2d80aa7f1aaac90e309682c0534a32f93c5398fcd881cccdc2
Absent blocks (the sentences the package quotes as its basis):
- The Standard says the proportion of cash and/or receivables relative to other assets is not taken into consideration (4.1).
- None of the Standard's tests is a counterparty rule other than the political-support clause (1.5).

## sec-srilanka
Read in full or in part 2026-12-21 from the saved copies; the 2026-02-26 directive enclosure is a scan (no text layer; read by OCR on 2026-12-21, values identical); the quotes are cited from the 2024 issue, which has a text layer and the same values.
- seclk: https://www.sec.gov.lk/wp-content/uploads/2026/02/Directive-on-Whitelist-Indices-dated-26th-February-2026.pdf
  sha256 as served: 6a3c5c0cb236247d11c48a09a14f8aac5a56a3a411556bfa1526e6711aa5893e
- seclk-2024: https://www.sec.gov.lk/wp-content/uploads/2024/09/Directive-on-Whitelist-Indices.pdf
  sha256 as served: 3d294fe9f23a995691a249cfacc0095611231ae09605b83ce0ed75fd655e1a7d
- seclk-dirs: https://www.sec.gov.lk/directives-and-circulars/
  sha256 as served: cf964cca4d2200907a99f26c7889359ade1a70c9976f5f433739f707b608a573
- seclk-gl: https://www.sec.gov.lk/wp-content/uploads/2026/03/GUIDELINES-APPLICABLE-FOR-ACCREDITED-SHARIAH-SCHOLARS.pdf
  sha256 as served: 46ba44d38457d241aef616a6c0ae81dffe1e06eb0d1b91da078703c5bd7dd2d9
- psx-cur: https://www.psx.com.pk/psx/themes/psx/uploads/brochure-all-shares-Islamic-index-of-pakistan.pdf
  sha256 as served: 452cc905909046386e84b1e12c8eb0193aa83b7505060e076fd994a881cc3857
Absent blocks (the sentences the package quotes as its basis):
- None of the four tests is a counterparty rule.
- None of the four tests is a receivables-and-cash ratio: receivables and cash are the liquidity test's liquid assets.

## cmda-maldives
Read in full or in part 2026-12-21 from the saved copies; Regulation No. 2013/R-55 (English, Dhivehi); the regulation page and list of regulations read for currency.
- cmda-r55: https://cmda.gov.mv/storage/uploads/BkoMXzqd/dlovhqad.pdf
  sha256 as served: 7d1619d8225214584ed8f30948f637a257dc3f37046825f0986e63ed80218c24
- cmda-r55-dv: https://cmda.gov.mv/storage/uploads/Ejo63Qwr/udll8vg7.pdf
  sha256 as served: 11e1948d32a8cd3f399b02004fd1e8f6a38d82c6bf868239e812752a395ff26d
- cmda-r55-page: https://cmda.gov.mv/en/regulations/regulation-on-shariah-screening-of-equity-securities
  sha256 as served: 51909768229d60110ff34a790f609a37212fda1361769a4c38811f64b0c7c837
- cmda-regs: https://cmda.gov.mv/en/regulations
  sha256 as served: 55411def6c0e96cf450c712801178901b2698f09ceeb816431a147882540ff53
- cmda-sac: https://cmda.gov.mv/storage/uploads/xRwXK8oW/9rbgz0jl.pdf
  sha256 as served: d73b849268c860a8dae2366129dbecf63da77bdbdc1d4035dd1b0a12cc06c6ba
- cmda-sac-a1: https://cmda.gov.mv/storage/uploads/MwLK78or/3k9fjpot.pdf
  sha256 as served: 4e2dc4af8c233d1c0d1b5e717b76d78d5d297e716d2d7aed79e42112520836e1
- cmda-rulings: https://cmda.gov.mv/en/cmsac-rulings
  sha256 as served: da094447b03f27b4440e6a78d9abbd482e8ff0a3fea47e87e1dbe78dfa318db4
- cmda-guidelines: https://cmda.gov.mv/en/guidelines
  sha256 as served: 34d2c370f80b64aa01682396a2ab7ec422ac383a4ad947cd73df4643ef51fb47
Absent blocks (the sentences the package quotes as its basis):
- None of the three tests is an illiquid-assets floor.
- None of the three tests is a counterparty rule.
- No clause states an investor-conduct or share-class rule.
- None of the three tests is a receivables-and-cash ratio.

## bbi-sase
Read in full or in part 2026-12-21 from the saved copies; BBI's list page (Bosnian, English) and its 2016 brief; SASE's UP-027 edition 1.2 and index page read for the index's edition.
- bbi-sase: https://bbi.ba/pravna-lica/investicije/bbi-sase-lista-kompanija/
  sha256 as served: 15dc5ca2094bf2b773fe1905e7671f36f04fbc9fce7d88d02724590a806f7de4
- bbi-sase-en: https://bbi.ba/en/legal-entities/investments/bbi-sase-list-of-companies/
  sha256 as served: 3e85fe8e9bbddf2cc11d91d1f28f5538cd7adca52d26d57d5e288269c72113cd
- bbi-2016: http://www.sase.ba/v1/Indexi/Ukratko%20o%20metodologiji%20BBI.pdf
  sha256 as served: 4de8fd6e8cfb32d3efc45b0fbcf22e2e5874eeba4fc6f23efb795d3cff4d30ba
- sase-up027: https://www.sase.ba/v1/Indexi/Metodologija_2026_SASE-BBI.pdf
  sha256 as served: 5c7d03b852766a44afe422586988ab3032e361747447ec6a370fb5b197986a74
- sase-idx: https://www.sase.ba/v1/Tr%C5%BEi%C5%A1te/Op%C4%87e-Informacije/Indexi-SASE
  sha256 as served: 24be95c678951494e44c9f6a902a0b9f3c5891f51f7392060868fca5aabae4ba
Absent blocks (the sentences the package quotes as its basis):
- None of the four tests is an illiquid-assets floor; B10's 50% ceiling on cash plus receivables is its mirror.
- None of the four financial tests is a counterparty rule.
- BBI's list names SASE-listed companies only; no published list is carried as a block.

## nifty-tasis
Read in full or in part 2026-12-21 from the saved copies; NSE methodology documents and the TASIS pages.
- nifty-m: https://www.niftyindices.com/Methodology/Method_NIFTY_Equity_Indices.pdf
  sha256 as served: 2c73e90ef0738c8b1634375ffa1c80e9235d63f4ec4c459424ec00c8ed962249
- nifty-page: https://www.niftyindices.com/indices/equity/thematic-indices/nifty50-shariah
  sha256 as served: 0499d766a8165f56eb5cb5a2d878582952dc856b00f08647a04aa43fce5f44f7
- nifty-meth: https://www.niftyindices.com/resources/index-methodology
  sha256 as served: 691b68123f00d62dc16dad54899eb2c77121f5f9795b081d878d40d90345ef55
- nifty-2020: https://www.niftyindices.com/Methodology/Method_Nifty_Shariah_Indices.pdf
  sha256 as served: 266d1e9397be1ab6b2efedbdd4ce7535cedfa22966d004a5764da670f396727d
- tasis-faq: https://tasis.in/faq
  sha256 as served: 32ae6e6f51526ed4f5aacc27e8ac6b9a43a60b3dd6ba5f8763239345ec77c89a
- tasis-norms: https://tasis.in/faqquestion/12/16/0/23
  sha256 as served: 5edbbcde1e5721628862860820f8d2034ef5efb894439e79402641b140b2a420
- tasis-debt: https://tasis.in/faqquestion/12/16/0/51
  sha256 as served: a17413e189cac89bf72b52535c622918da614237e0af7fdea32478611aa28b0d
- tasis-ibi: https://tasis.in/faqquestion/12/16/0/52
  sha256 as served: 36abf6f18ef295f154a4a0bbc7fff8bbecd5429fd49f7ac4d0532ecacc285d77
- tasis-basis: https://tasis.in/faqquestion/12/16/0/64
  sha256 as served: 93e3b389dced38c5001e322caeba98f4319b42fcb6a668d957667d2eff95b38b
- tasis-valid: https://tasis.in/faqquestion/12/16/0/72
  sha256 as served: dee76a45c94804170595148ebc8d801d5ee3c1e3df062f18744243a88c7b87db
- tasis-ind: https://tasis.in/faqquestion/12/10/0/10
  sha256 as served: f75e70c9610d46229f5c00c9cefa6cec9e1c3f1e76772127e128c435c02f606c
- tasis-media: https://tasis.in/faqquestion/12/10/0/42
  sha256 as served: da50fce489c1445ddd0604cc3058389480dc9cb77ce8b34fbd04dc353db7feaa
- tasis-sw: https://tasis.in/faqquestion/12/10/0/60
  sha256 as served: 6cbf4d7fc2c0e78b94f709c88c4513add65e069c1d25ef78f9ccd5292df307a3
- tasis-sec: https://tasis.in/faqquestion/12/11/0/12
  sha256 as served: d1206e1bd856852b551c17059a5919c69968c61344baeb6ea805515abdede42a
- tasis-inv: https://tasis.in/faqquestion/11/23/0/81
  sha256 as served: d0cda39ea80cd788be483af18a34c55a3e5002c13099d3362476fc131ec1b02f
- tasis-purge: https://tasis.in/faqquestion/3/0/0/30
  sha256 as served: d39bc23ad982b96d43be4afeaff345a44eb8c339f7c064072aeb1bfc68d5ab8f
- tasis-ipo: https://tasis.in/faqquestion/14/24/0/88
  sha256 as served: 5b60d408c43033c768186d7dba74d8e578874580126d38e50527df262d916c0d
- tasis-ipo-sell: https://tasis.in/faqquestion/14/24/0/86
  sha256 as served: e0b38795f29aeedc5b0a13536e2625e4e9c8bed408e87e3bb01b0e18a47fc9a9
- tasis-pf-der: https://tasis.in/faqquestion/16/25/11/34
  sha256 as served: d4727a3cde1e2dc51953e18a3f9f199d446cf1d36b8149541b2b62082c807e6b
- tasis-art16: https://storagetasisbiz.blob.core.windows.net/tasiscontainer/04102022_131305504.pdf
  sha256 as served: 39673d8dabe433309e6d5bc8038cd4736a66ecc6b45a57276c2d4ef246bfe161
- tasis-art17: https://storagetasisbiz.blob.core.windows.net/tasiscontainer/05102022_063356574.pdf
  sha256 as served: a058a1e592e2df8d46bec90d50f926ee6d515af8c923421cb0d24364e8d5031a
Absent blocks (the sentences the package quotes as its basis):
- The norms are a closed list of three: debt, interest income and liquid assets.
- None of the three norms is an illiquid-assets floor: the liquidity test is B10.
- NSE's index constituents are index construction and are not carried as a published list.

## solactive-world-shariah-select
Read in full or in part 2026-12-21 from the saved copies; Solactive's guideline PDF, its index page and announcements page (the last two CHANGED since the design; only the PDF is quoted for rules).
- solwess-gl: https://solactive.com/downloads/Guideline-Solactive-SOLWESS.pdf
  sha256 as served: bb04f746ff32bf62544271cdf230080834de29ed9eb731379a48a194cf7d8f19
- sol-ann: https://www.solactive.com/news/announcements/
  sha256 as served: b997446ad22291f6c6a5acc9b74cb12f69323edfdadde4e3ac57bcbd59c0f02d
- sol-idx: https://www.solactive.com/index/DE000SL0QHE7/
  sha256 as served: 0a98809e5d71563b3a81a8a71966dbcb1faa548e5be3b25c73e46c35ba4cb023
Absent blocks (the sentences the package quotes as its basis):
- The guideline states no illiquid-assets floor; its liquidity test (median daily value traded) is index construction and is not carried.
- The guideline states no counterparty rule.
- An index text: no share-class or conduct screen is stated.
- The guideline states no receivables-and-cash ratio.
- The guideline names no published list of compliant companies; the index's components are index construction and are not carried.

## almaqased
Read in full or in part 2026-12-21 from the saved copies; the Almaqased Center's 2026 report (pp. 2-11 are the methodology), its yearly list page and its methodology page (both CHANGED since the design), and its 2025 report.
- almq: https://almaqased.net/wp-content/uploads/2026/financial-statements-study-2025.pdf
  sha256 as served: e05d66f8bc5a3251707d2da570e6f25310e488f65a872e3fa78a2928ee828842
- almq-list: https://almaqased.net/cleansing-calculator/%d9%82%d9%88%d8%a7%d8%a6%d9%85-%d8%a7%d9%84%d8%aa%d8%ad%d9%84%d9%8a%d9%84-%d8%a7%d9%84%d9%85%d8%a7%d9%84%d9%8a-%d9%84%d9%84%d8%b4%d8%b1%d9%83%d8%a7%d8%aa/
  sha256 as served: f43d8800b1e28a5cc1098da74655d07db6df10a1a9839b3836fa5fcfe1fe4122
- almq-web: https://almaqased.net/cleansing-calculator/%d8%a7%d9%84%d9%85%d9%86%d9%87%d8%ac%d9%8a%d8%a9-%d9%81%d9%8a-%d8%af%d8%b1%d8%a7%d8%b3%d8%a9-%d8%a7%d9%84%d8%b4%d8%b1%d9%83%d8%a7%d8%aa/
  sha256 as served: 5c97ba359f390bf1571d58b69aa74ff19765c6a9f9d341263daa705005acd88a
- almq-2025: https://almaqased.net/wp-content/uploads/2025/08/%D8%AA%D9%82%D8%B1%D9%8A%D8%B1-%D8%B9%D8%A7%D9%85-2024-%D8%A7%D9%84%D9%85%D9%82%D8%A7%D8%B5%D8%AF.pdf
  sha256 as served: e4195a95d9b8ebabd06f196f1a47894ff220349e798ba83a081fd468fa1d2da0
Absent blocks (the sentences the package quotes as its basis):
- The report states no illiquid-assets floor.
- The report states no counterparty rule.
- The report states no conduct rule.
- The report states no receivables-and-cash ratio.
- The centre's yearly list covers the Saudi main market, Nomu and traded REITs only; it reaches no US filer and is not carried as a block.

## alrajhi-capital
Read in full or in part 2026-12-21 from the saved copies; Al Rajhi Capital's Arabic and English guidelines pages and Shariah Group page (all CHANGED since the design) and its product controls nos. 1, 2, 5 and 6.
- alrc-ar: https://alrajhi-capital.sa/shariah-group/about-us-guidelines
  sha256 as served: 5bc88087d03ccddb0dabe26df1cfb257b56724006abeac07ec8fe1768cd8d987
- alrc-en: https://alrajhi-capital.sa/en/about%20us/shariah%20group/about%20us%20guidelines
  sha256 as served: 5a308ecedf31ced5e23664cedc3fc8c96ec9cca99cdcfb465d44543665c6f021
- alrc-sg: https://alrajhi-capital.sa/ar/about-us/Shariah-Group
  sha256 as served: 2b15704d5ac0df129427294f5c5d84772cc1c144130101c9cda9c0659d3c1fbc
- alrc-pc6: https://alrajhi-capital.sa/-/media/Feature/AlRajhiCapital/PDFs/Shariah-groups/Shariah-Regulations/AR/6-The-Mechanism-for-Calculating-The-Prohibited-Income-AR.pdf
  sha256 as served: 5428144953e1d3026b6627beed572b05d8bc8608d84196edc50cdae30cd1aacc
- alrc-pc5: https://alrajhi-capital.sa/-/media/Feature/AlRajhiCapital/PDFs/Shariah-groups/Shariah-Regulations/AR/5-Local-and-International-Brokerage-of-Securities-AR.pdf
  sha256 as served: 80070ac42650069078720342f9fdb07e8948414754ca8f1812c0a4768957de56
- alrc-pc2: https://alrajhi-capital.sa/-/media/Feature/AlRajhiCapital/PDFs/Shariah-groups/Shariah-Regulations/AR/2-Discretionary-Portfolios-AR.pdf
  sha256 as served: 8610219cc41ccaa8482c185e8ddfdf479ba9bb1a06e41f771f15d83afabac103
- alrc-pc1: https://alrajhi-capital.sa/-/media/Feature/AlRajhiCapital/PDFs/Shariah-groups/Shariah-Regulations/AR/1-Investment-Funds-AR.pdf
  sha256 as served: 9a2d9e694f81f3c6631ed50f0a9fc185a4c297cf3bbb68c5fa9a78f9c65d33bc
- alrc-2021: https://alrajhi-capital.com/-/media/Feature/AlRajhiCapital/PDFs/Shariah-groups/Arabic/Mechanism-for-disposing-of-the-illicit-element-AR.pdf
  sha256 as served: ed10be8cfdcec1d41e83e624d968c7924fda4adf7ba39cc9fb1ad91cb8ec328c
Absent blocks (the sentences the package quotes as its basis):
- The conditions list states no deposits or securities ratio; interest-bearing deposits reach the screen through their income, in B3.
- The conditions list states no illiquid-assets floor.
- The conditions list states no counterparty rule.
- The conditions list states no receivables-and-cash ratio.
- The publisher's quarterly list covers Saudi-listed securities by exchange symbol only; a US filer is never on it, and it is not built.

## kib-shares
Read in full or in part 2026-12-21 from the saved copies; KIB's fatwa book (June 2024, second edition) and its home, About, Corporate Governance and English pages.
- kib: https://www.kib.com.kw/dam/jcr:88db2f32-61a8-49a9-a855-bf5e6aff1325/KIB%20FATWA%20BOOKLET%2018x25-June%202024.pdf
  sha256 as served: 083b7f578e0b140494421e0e479ec522266bb121a30ad2d7bc5cb9c05fc9bca2
- kib-home: https://www.kib.com.kw/home/Personal.html
  sha256 as served: c2ba853976427e1acc16f0761772ce81f4b0b61947b789096cc68508fe357508
- kib-about: https://www.kib.com.kw/home/Personal/about-us.html
  sha256 as served: 53cb9f598dd56463505308efae93c6298e0ca809928e5c890424e2eae6f12581
- kib-gov: https://www.kib.com.kw/home/Personal/about-us/Corporate-Governance.html
  sha256 as served: 3025a6ab56ceb87e1a27dff1e5ff41a5ce34d13676e7c77daf75dfdc52ed588f
- kib-en: https://www.kib.com.kw/en/home/Personal.html
  sha256 as served: d2b189beb2bcb43eb8ecb9dc678c0923954b1fc293e46e79ec7cd31136125f26
Absent blocks (the sentences the package quotes as its basis):
- The conditions of Resolution 2011/05 are a closed list with no illiquid-assets floor; SS-21's 3/19 is not adopted.
- Resolution 2011/05 states no counterparty rule.
- The share resolutions state no investor-conduct rule.
- Resolution 2011/05 has no cash-and-receivables ceiling.
- The specialist office's periodic list (2011/05 (7)) is unnamed and unpublished; no list is carried as a block.

## bisb-bahrain
Read in full or in part 2026-12-21 from the saved copies; BisB's two fatwa volumes (1979-2014; 2015-2021) and its publications pages, English and Arabic.
- bisb-fatawa: https://www.bisb.com/sites/default/files/Fatawy-Booklet.pdf
  sha256 as served: 9f64884448fe42f4dcd5bcf1b9806e93a67fd3fd817a2dafe56982f4993cd1f3
- bisb-fatawa-2: https://www.bisb.com/sites/default/files/2023-10/BisB-Fatawa-Book-Final-V10.pdf
  sha256 as served: 33fce30ab9a9e0a24af6f3a6cef462cd51e85a95910c5f40dc3c9dd5e2e1ffff
- bisb-pubs: https://www.bisb.com/en/fatawy-and-publications-sharia
  sha256 as served: 9d8cabac088e738ebad25a44b033f5443cc136259d4176bf0bd1b027eb479acd
- bisb-pubs-ar: https://www.bisb.com/ar/fatawy-and-publications-sharia
  sha256 as served: 97c8838a7fc49a2bedf9cb5fec80f011f6346159f64cbfb8726a1893c69583fd
Absent blocks (the sentences the package quotes as its basis):
- Fatwa 20/8 states no counterparty rule.
- Fatwa 20/8 has no cash-and-receivables ceiling.
- The Board publishes no list of compliant shares.

## ratings-intelligence
Read in full or in part 2026-12-21 from the saved copies; the vendor's Shariah screening page and its board page.
- ri-page: https://www.ratingsintelligence.com/shariah-screening.html
  sha256 as served: 317146efc0918edd4bdb5afc5a431a6b4ca7b27556c84d313b183a7a9b8c7d8b
- ri-board: https://www.ratingsintelligence.com/shariah-supervisory-board.html
  sha256 as served: db847785f3656e203829358fe2ea67bb5147f93b80934f542e577e71a239474d
Absent blocks (the sentences the package quotes as its basis):
- The page states no illiquid-assets floor.
- The page has no counterparty rule; sales to the alcohol industry are counted in B3.
- The page states no investor-conduct rule.
- The page has no receivables or cash ceiling; the earlier receivables test is not in the served text.
- The vendor's list is a web service; no list is carried as a block.
- The page states no buffer, band or grace; stocks are reviewed daily, as its data basis says.

## islamicly
Read in full or in part 2026-12-21 from the saved copies; Islamicly's main screening page, board update (2026-07-28 meeting), 90-day ruling, retail criteria page, certificate page and 2022 post (all but the Annexure scan and the main page CHANGED or new since the design; the Annexure PDF is an image-only scan with no text layer).
- isl-annex: https://pic.islamicly.com/certificate/islamicly/Islamicly_Shariah_Stock_Screening_Certification_English.pdf
  sha256 as served: 9166596ccd6219b8c4417e98d4a0d5c3dc82b558522cf790a827fcdf35fdd2a4
- isl-page: https://www.islamicly.com/home/screeningProcess
  sha256 as served: 264fd18dc0a0186258385be160767cefef8ab52a900ffb93177ba5967c06018e
- isl-grace: https://blog.islamicly.com/guide-to-halal-investing/stock-changes-shariah-compliance/
  sha256 as served: 2ab1f25b121b4171b86f2549d92b3e26035873581dac80897e31d3aeda1c912e
- isl-update: https://blog.islamicly.com/guide-to-halal-investing/important-update-enhancement-to-the-shariah-screening-criteria/
  sha256 as served: 8e746159bab0c692cbe8975bcd34bd390a54801e98e12492a0b55547806b0e2b
- isl-certs: https://blog.islamicly.com/certificates/islamicly-stocks-shariah-certificate/
  sha256 as served: 363918dc61c0e3c5224f7a873e2a934a58578e7c91baed4c05661437028af73f
- isl-crit: https://blog.islamicly.com/screening/
  sha256 as served: 6133b602d5ad84fcad0e0b76a0360ce28fe2ebbeba0e95886bf7a09c5090eb89
- isl-ri: https://blog.islamicly.com/guide-to-halal-investing/does-your-halal-stock-screening-app-follow-best-industry-practice/
  sha256 as served: 54aa1aa961b0427988803a265925b0dd66814d56e007c58a64e05bc3a73827b6
Absent blocks (the sentences the package quotes as its basis):
- The Annexure and the main page state no illiquid-assets floor.
- The Annexure and the main page state no counterparty rule.
- The Annexure and the main page state no conduct rule.
- The Annexure removed the receivables test in June 2024 and has not reinstated it; the main page's 49% line is the pre-2024 text.
- The publisher's platform lists compliant stocks by login; no list is published in the Annexure.

## edge-alamin
Read in full or in part 2026-12-21 from the saved copies; Edge-Alamin's page, 2026 criteria report, shariah-compliant list and blog.
- edge-sc: http://www.edgeamc.com/pdfs/EDGEALAMIN/shariah-charter.pdf
  sha256 as served: 6750b898ea15d67245216bbc8d39ecd92aa84b3f458a631ed5b2ecb3810e9cb3
- edge-blog: http://www.edgeamc.com/blog/shariah-mutual-fund-bangladesh-screening-methodology
  sha256 as served: 2f4bb25f8fd3ea1ed6033d8d823a5f80427816f62bd73d708383909bf060a4ff
- edge-cr26: http://www.edgeamc.com/pdfs/EDGEALAMIN/Compliance_Report_2026_06_30.pdf
  sha256 as served: e4b2e0c1e47d19d1253b21bf1bb1fe59391fd88bd47a6cb39710fc98d3b24aad
- edge-page: http://www.edgeamc.com/edge-alamin-shariah-consumer-fund
  sha256 as served: 14f8790c04833ee2fbdc27357394176d3f56349e6b67550e77b31a1c0b3e61b2
Absent blocks (the sentences the package quotes as its basis):
- The charter weighs and declines a liquid-asset floor and the par rule, following AAOIFI SS 59 clause 8/1 (pp18-20); it states no illiquid-assets floor.
- The charter and its English summary state no counterparty rule.
- The fund's universe is its trust deed's mandate, a Bangladeshi exchange index, and no list of compliant companies is published in the charter.

## taurus-ethical
Read in full or in part 2026-12-21 from the saved copies; Taurus Mutual Fund's scheme documents, addenda, certificate and the BSE 500 Shariah methodology.
- taurus-sid: https://www.taurusmutualfund.com/sites/default/files/2025-11/SID_Ethical_Fund.pdf
  sha256 as served: 548577c347ec4254bb07ea07ce86b1231209e65a7ebf790e36d2bde35f4a9440
- taurus-sid-fund: https://www.taurusmutualfund.com/sites/default/files/2025-06/SID_Ethical_Fund.pdf
  sha256 as served: 2e50c3a38245a8a23a35079224134e394b68c7884a59cd7dd1a595791bd7c8b6
- taurus-sids: https://www.taurusmutualfund.com/sid
  sha256 as served: 701cc587dfa8942db10803d36cccd7e55ffac48d47d1afa45bf78c761661941b
- taurus-fund: https://www.taurusmutualfund.com/taurus-ethical-fund
  sha256 as served: 7e317e8c450b22930f28b7c12f321980bd674f8088fbcb045d08ed9c7bbb9983
- taurus-addenda: https://www.taurusmutualfund.com/addendum-notices
  sha256 as served: 228e96b798957dc4f64cc9d0ead1f18e6a55a401189bc53cf6fc9b1b0653108a
- taurus-add24: https://www.taurusmutualfund.com/sites/default/files/2025-03/addendum_04_03_2025.pdf
  sha256 as served: 3b671603d3be179e3920e690c78ade773b4fd2d682650e98cd8366d05440ef2f
- taurus-add13: https://www.taurusmutualfund.com/sites/default/files/2026-03/addendum_06_03_2026.pdf
  sha256 as served: 3444146962054939325296e5d49dadfb8a27f7861c8a08a8bf87dc3abaf6b07e
- taurus-add06: https://www.taurusmutualfund.com/sites/default/files/2026-10/addendum_30_09_2026.pdf
  sha256 as served: 1f8d8cf1a1ae1af5dff4d0661ae78cc648140ba3767fa60e6c899da018687fde
- taurus-kim: https://www.taurusmutualfund.com/sites/default/files/2025-06/KIM_Ethical_Fund.pdf
  sha256 as served: 1c9d5d9f2c8197c4614f2744731480b1cf82b5f7f3b1308d4fd05864f1bd4384
- taurus-cert: https://www.taurusmutualfund.com/sites/default/files/2026-07/Taurus_Shariah_Audit_Certificate_2025_26_0.pdf
  sha256 as served: f16cf06b513782f4b0a0d163ce33893310c8e009a40c2183b16de9b8653d6a5f
- bse500sh-m: https://www.bseindices.com/Downloads/BSE_500_Shariah_Methodology.pdf
  sha256 as served: f23c794144f9bb024e2ff5d63b6de7aa5144c9b42f76ed0f71b3d4bc4d86e7a0
Absent blocks (the sentences the package quotes as its basis):
- The framework's financial screen is a closed list of two criteria (p. 42): debt and interest income; it states no ratio of interest-bearing assets.
- The framework states no illiquid-assets floor.
- The framework states no counterparty rule.
- The framework states no receivables-and-cash ratio.
- The framework names no published list; the BSE 500 Shariah index's universe is index construction, holds no US filer and is not carried.

## snb-capital
Read in full or in part 2026-12-21 from the saved copies; SNB Capital's public funds' terms (a Saudi equity fund's, 2026-08-20; a sector equity fund's, 2025-06-24; a third fund's, 2026-07-16, read in presentation forms the quote gate cannot match) and two fund pages.
- snbc-tc: https://snbcapital.com/documents/529288/0/SNB+Capital+Saudi+Dividend+Equity+Fund+T%26Cs.pdf/e5344927-502c-d516-ab9e-760df3261864?t=1788436238422
  sha256 as served: 82f2d52c3bceeb864a9885af6f6568d3adc33ca863db79616ee8257fb0d01dc1
- snbc-tc2: https://snbcapital.com/documents/529288/0/MSEF-Ar.pdf/8b1b9e6d-8b13-255a-b425-ef0fee5c9557?t=1753354374470
  sha256 as served: a4f2ceeaa856f599d19dbc533eb1134acb233e6e3e74f38d54c4ee3e44abbffd
- snbc-page: https://snbcapital.com/w/snb-capital-al-ataa-saudi-equity-fund
  sha256 as served: 9932fac173580075d9e57983721364e022fb5aaea695e9d7061c732141d124b7
- snbc-page2: https://snbcapital.com/w/snb-capital-healthcare-education-sectors-fund
  sha256 as served: 08276472c84eaa42c2ae003a32b4a5d25595d5951610ecfe447b30cb502961a3
- snbc-tc-cma: https://cma.gov.sa/Market/imf/Documents/0523-1-01-011.pdf
  sha256 as served: 82f2d52c3bceeb864a9885af6f6568d3adc33ca863db79616ee8257fb0d01dc1
- snbc-tc2-cma: https://cma.gov.sa/Market/imf/Documents/0523-1-01-004.pdf
  sha256 as served: a4f2ceeaa856f599d19dbc533eb1134acb233e6e3e74f38d54c4ee3e44abbffd
- snbc-tc3-cma: https://cma.gov.sa/Market/imf/Documents/0553-1-01-032.pdf
  sha256 as served: a23db45f1084ae0c2002df36e1549d3866e1fbd27d32cea3c2f965ceeed54a16
Absent blocks (the sentences the package quotes as its basis):
- The controls state no illiquid-assets floor.
- The controls state no counterparty rule.
- The controls state no cash-and-receivables ceiling.
- The manager publishes no list of compliant shares in the terms.

## alinma-investment
Read in full or in part 2026-12-21 from the saved copies; Alinma Investment's Saudi equity fund's terms (updated 2026-03-29), four more funds' terms (the regulator's copies) and the fund page.
- alnm-tc: https://alinmacapital.com/-/media/Project/Alinma/PDF/Endowment-Investment-Funds/fundamental-changes/non---fundamental-changes-to-Alinma/0511-1-01-002.pdf
  sha256 as served: 4aaceb71d772fb75fb8c1c256ec9c23ed4a49b94aa0b05b4aeefedefb5099014
- alnm-page: https://alinmacapital.com/Mutual-Funds-Pages/ALINMA-SAUDI-EQUITY-FUND?fundcode=111111-000
  sha256 as served: 7ad4769ccd5d736010f9ef5ac9ab57f4f394a0d08ae1b45632ef84bd56327395
- alnm-tc-cma: https://cma.gov.sa/Market/imf/Documents/0511-1-01-002.pdf
  sha256 as served: 4aaceb71d772fb75fb8c1c256ec9c23ed4a49b94aa0b05b4aeefedefb5099014
- alnm-tc2-cma: https://cma.gov.sa/Market/imf/Documents/0511-1-23-100.pdf
  sha256 as served: 338d274e7e4bd7e40d51209864d9000cc8d37ca3f255082991f669f2181c3c36
- alnm-tc3-cma: https://cma.gov.sa/Market/imf/Documents/0511-1-23-004.pdf
  sha256 as served: df54444e50b40f188fede9f1c77f9a0e6bb588d4bdca2ca2a6ee0aea8bbe3c87
- alnm-tc4-cma: https://cma.gov.sa/Market/imf/Documents/0511-1-01-017.pdf
  sha256 as served: bac0b0b3e686ebd9dd08c880966866bedbed31debff70a56c1167cd07ddac533
- alnm-tc5-cma: https://cma.gov.sa/Market/imf/Documents/0511-1-23-101.pdf
  sha256 as served: 33ac0b8755eac497e0a47d8582ecb4075a8a0bfe9a1cc1f3c6771051a1c45bb2
Absent blocks (the sentences the package quotes as its basis):
- The standards state no illiquid-assets floor.
- The standards state no counterparty rule.
- The standards state no cash-and-receivables ceiling.
- The manager publishes no list of compliant shares; the fund's benchmark, provided by a data vendor, is rebuilt quarterly from the compliant listed shares and no list is carried as a block.

## derayah-saudi-equity
Read in full or in part 2026-12-21 from the saved copies; one public Saudi equity fund's terms (updated 2026-09-27), the regulator's copy and the fund page.
- drys-tc: https://web.derayah.com/wp-content/uploads/2023/10/Derayah-Saudi-Equities-Fund-TnC-1026-.pdf
  sha256 as served: d09e8a62d0b37cd31dc8bca25cecba17b698f357c336588793d5551ea1c157ac
- drys-page: https://web.derayah.com/ar/products/derayah-saudi-equity-fund/
  sha256 as served: d1808665d230a91474ff2bf6e96669596e438b3fb164fb8e4bba3c435b24a873
- drys-tc-cma: https://cma.gov.sa/Market/imf/Documents/0564-1-23-037.pdf
  sha256 as served: d09e8a62d0b37cd31dc8bca25cecba17b698f357c336588793d5551ea1c157ac
Absent blocks (the sentences the package quotes as its basis):
- The annex states no illiquid-assets floor.
- The annex states no counterparty rule.
- The annex states no cash-and-receivables ceiling.
- The fund's committee approves a list that is not in the terms and not linked from the fund page; it is not carried as a block, and the stated criteria alone decide (DRYS-Q8).

## derayah-opportunistic
Read in full or in part 2026-12-21 from the saved copies; one public Saudi equity fund's terms (updated 2026-09-27), the regulator's byte-identical copy, a second Derayah fund's terms and the fund page.
- dryo-tc: https://web.derayah.com/wp-content/uploads/2024/08/Derayah-Opportunistic-Saudi-Equity-Fund-TnC-1026-.pdf
  sha256 as served: 52279d9ec87d8c508bc94b5eaba54ed3641b27a05568a70ddc2cc065d74cf59a
- dryo-page: https://web.derayah.com/ar/products/derayah-opportunistic-saudi-equity-fund/
  sha256 as served: 062398ddbd9db5aacc2238bbb5751f40a5a0ba283b90601c834525cad1bad02c
- dryo-tc-cma: https://cma.gov.sa/Market/imf/Documents/0564-1-23-044.pdf
  sha256 as served: 52279d9ec87d8c508bc94b5eaba54ed3641b27a05568a70ddc2cc065d74cf59a
- dryf-tc-cma: https://cma.gov.sa/Market/imf/Documents/0564-1-01-014.pdf
  sha256 as served: 91eb2b43d474263ab3a4cacf0565dac1bceb3b171c1c649b51cab6b5514b4a44
- dryo-cma-list: https://cma.gov.sa/Market/imf/Pages/default.aspx?view=6A8AFB6F-8BD6-4E92-B4DE-7A2438BFE282&FilterField1=Managers&FilterValue1=%D8%B4%D8%B1%D9%83%D8%A9%20%D8%AF%D8%B1%D8%A7%D9%8A%D8%A9%20%D8%A7%D9%84%D9%85%D8%A7%D9%84%D9%8A%D8%A9%E2%80%8B%E2%80%8B
  sha256 as served: 453914d247cf7baeb11be5d4ea3e1e4b5ac467b54fd3733a7cd7406d67cfafac
Absent blocks (the sentences the package quotes as its basis):
- The annex states no illiquid-assets floor.
- The annex states no counterparty rule.
- The annex states no cash-and-receivables ceiling beyond B2's.
- The annex publishes no list of compliant shares.

## bse500-shariah
Read in full or in part 2026-12-21 from the saved copies; the BSE 500 SHARIAH Index Methodology (August 2026, saved from the publisher's link; its sha256 equals the design's), the index page, the index list and the notices page (the last two script-rendered, no text).
- bse500sh-page: https://www.bseindices.com/indices-details/code/1012
  sha256 as served: d2dc97a978c99a10fbe93e081f7494c8eebc57ee8684f22773327055d810bcb7
- bse-idx: https://www.bseindices.com/Downloads/Index_Master_Data.pdf
  sha256 as served: 1a6b1c66bfe9b9bdfc0e435b2a5177cf87d344c55854431793fbcb23c8632f95
- bse-notices: https://www.bseindices.com/notices
  sha256 as served: d2dc97a978c99a10fbe93e081f7494c8eebc57ee8684f22773327055d810bcb7
- bse500sh-m: https://www.bseindices.com/Downloads/BSE_500_Shariah_Methodology.pdf
  sha256 as served: f23c794144f9bb024e2ff5d63b6de7aa5144c9b42f76ed0f71b3d4bc4d86e7a0
Absent blocks (the sentences the package quotes as its basis):
- The methodology's accounting screen is a closed list of two thresholds (p. 4); it states no ratio of interest-bearing assets.
- The methodology states no illiquid-assets floor.
- The methodology states no counterparty rule.
- The methodology states no cash-and-receivables ceiling.
- The publisher's list of compliant stocks is supplied by ShariahCap LLP and is not published in the methodology.
## iifa-oic
Read in full or in part 2026-12-21 from the saved copies; the International Islamic Fiqh Academy's English resolution pages (Nos. 9, 10, 60, 63, 86, 87, 130, 222, 224, 226, 238, 262) and its list of sessions; the Arabic copies were saved but not quoted.
- iifa-63: https://iifa-aifi.org/en/32438.html
  sha256 as served: 7292a816f404834315be05f611b599c7a4caaa72c68d11871d6b717bc15e8e91
- iifa-63-ar: https://iifa-aifi.org/ar/1845.html
  sha256 as served: 093a910e59a604112f555a85eda88116f0015a9f730c2015a2cec1b069317712
- iifa-77: https://iifa-aifi.org/en/32481.html
  sha256 as served: ce3c58c18f582f08c99a817f0366c922fb0565448edb9dfad6a3eccd5b142d76
- iifa-87: https://iifa-aifi.org/en/32514.html
  sha256 as served: 1bbfba0290fd302b45c6bd8a907a4613b9e843f7544eed30b5f036a02f289fd3
- iifa-87-ar: https://iifa-aifi.org/ar/1994.html
  sha256 as served: 3300c50dc10ea9152210d0ec594a3cf47ede85f578c4230cb95fc2dc38cf38c3
- iifa-130: https://iifa-aifi.org/en/32864.html
  sha256 as served: 10e8f5b4bbd5a1963e045fd77d6d8f1671df0d2264917e8e8da2719ff1019e9b
- iifa-130-ar: https://iifa-aifi.org/ar/2120.html
  sha256 as served: 1ee4a37403e1a015287cf5821f8f76b4c3d062fbd5a188a4d8b4e9ef82c2b089
- iifa-226: https://iifa-aifi.org/en/6228.html
  sha256 as served: 2a0ac0a5cfbfad16fc863e68e10ee50bbdf015abd8c26a3407c4556d08adbbc6
- iifa-226-ar: https://iifa-aifi.org/ar/4897.html
  sha256 as served: d4afb4ee318b1464e832f0ed5b5900d6b8ca33c5c828cc55c443b1e29da17323
- iifa-30: https://iifa-aifi.org/en/32300.html
  sha256 as served: 9cf05e1716f1c62bc71f317822e41b8cefa531e51673fc02eda4c8a471f35a7c
- iifa-9: https://iifa-aifi.org/en/32229.html
  sha256 as served: 27dadb93557334dee17c9973264da3336ba86af761aef4c9f225bf423f535d31
- iifa-10: https://iifa-aifi.org/en/32234.html
  sha256 as served: 40d950db9f3b3b423b02174963e45afdaecae51a0d5ffec7e4d941e5c3ab8cfc
- iifa-60: https://iifa-aifi.org/en/32428.html
  sha256 as served: e66acadd83ac88afa0dd81df140ddd2d8d805f3188b169b3aacd698dba738e9c
- iifa-86: https://iifa-aifi.org/en/32511.html
  sha256 as served: 488a7b28b7015fe573174afe82d9c2f98292bf241c6c587a7fdff77afded6f5f
- iifa-222: https://iifa-aifi.org/en/6238.html
  sha256 as served: 9b2b3cb3b2f9eef4e47e448220b4ad2b9394a50e9a379e5763210eaa3d306090
- iifa-224: https://iifa-aifi.org/en/6235.html
  sha256 as served: 07f307a372774c6883a238734ef48537cc08660a19d285f99697004dccadfe64
- iifa-238: https://iifa-aifi.org/en/33165.html
  sha256 as served: b2ecdcbd1399456e80a3a6a651a39595a44c503b5d24a7bca70e3e89d3df804c
- iifa-262: https://iifa-aifi.org/en/56070.html
  sha256 as served: bbeb83fc7eb7a96c13c7e7169f78d82e9eafc6f0b9ae0105ae2e0d0b2c9bf686
- iifa-sessions: https://iifa-aifi.org/en/sessions
  sha256 as served: 46c1056422e263fab24a954136d2aa5331f0ac9fc999afe219783875ce07992e
- iifa-sessions-ar: https://iifa-aifi.org/ar/%d8%af%d9%88%d8%b1%d8%a7%d8%aa-%d8%a7%d9%84%d9%85%d8%ac%d9%85%d8%b9
  sha256 as served: 38d8737c1f9744feca6c8743196dee2f255fa016d08b9e2ac692c8aa09452d38
Absent blocks (the sentences the package quotes as its basis):
- The resolutions state no purification rule; a passing company's B3 is zero.
- The resolutions state no drift buffer or sale timing.
- The resolutions state no counterparty rule.
- The resolutions state no cash-and-receivables ceiling.
- The Academy publishes no list of compliant companies and certifies none.

## hfc-palestine
Read in full or in part 2026-12-21 from the saved copies; the Higher Fatwa Council of Palestine's saved resolution texts (Arabic PDFs and pages).
- hfcp-103: https://www.darifta.ps/majles/show.php?id=201
  sha256 as served: 0a034c0354978be85d0f524c642d3bcd0b359a300e35dccb736a057a5812649c
- hfcp-133: https://www.darifta.ps/majles/show.php?id=240
  sha256 as served: 6f76b92bc364303a8089b928fb912ed279f7c017f5bec549fd85fa09896d4c55
- hfcp-143: https://www.darifta.ps/majles/show.php?id=250
  sha256 as served: c7cb674ad4adfa80288f25200b979383fece90c8039f2fb9232a63ab0745ebe8
- hfcp-211: https://www.darifta.ps/majles/show.php?id=428
  sha256 as served: b856d19a8c6167d7afb9159f5cf5706baf7605b8b27be30ba6f7ed9b258a7c1a
- hfcp-218: https://www.darifta.ps/majles/show.php?id=450
  sha256 as served: 70418c696b61f32ec41a0d3986484cb048a7378cff6e720afc5d5a4cab066115
- hfcp-51-2: https://www.darifta.ps/majles/show.php?id=65
  sha256 as served: fb292f447d2be4f45e3143c6e32aff4700b5883e80c38898605e46259e47fc97
- hfcp-4-1: https://www.darifta.ps/majles/show.php?id=1
  sha256 as served: 3f3617a44b7ae1493ec10cb91e5aafba9604df77fa2bf3f29b4bdefcb8b3a141
- hfcp-4-3: https://www.darifta.ps/majles/show.php?id=295
  sha256 as served: fc1917419fca24cdaf39a1605f667a6db8de51a7a7e1a61b56f310b15a1c65d0
- hfcp-6: https://www.darifta.ps/majles/show.php?id=4
  sha256 as served: bdff67047eea7c4ab260a9c1976a63363024b72d43b134db28b8856f8ba74f2f
- hfcp-7: https://www.darifta.ps/majles/show.php?id=5
  sha256 as served: 0325e45fd5df177aed33c1c2b942cb1bcc0cda645ae8a4084257781fa05578f8
- hfcp-10: https://www.darifta.ps/majles/show.php?id=11
  sha256 as served: 29518c15b82c9aab815d8dd38ec84470c19c874a1697d132712ddea51a21b368
- hfcp-21: https://www.darifta.ps/majles/show.php?id=33
  sha256 as served: d3d8e23ca0b2b04d7384a06fd3f7bd699cacaf4c430759aae551a65b378be43c
- hfcp-21-3: https://www.darifta.ps/majles/show.php?id=35
  sha256 as served: bcbe997d78c970c80a6d7fc5890d8f7d224bce51997b5413a12f4ce10f3ace26
- hfcp-26: https://www.darifta.ps/majles/show.php?id=40
  sha256 as served: fb4874aa300142e0b2c2b910a80915f8a88bd2812e0e51848df4baa7c28b9401
- hfcp-30: https://www.darifta.ps/majles/show.php?id=45
  sha256 as served: 92c9ee89c705a46fda2f334386fa2d79a0be6f6497fd8adc852d9f558d3d2966
- hfcp-47: https://www.darifta.ps/majles/show.php?id=57
  sha256 as served: 1d92149e201b9b78ec172dcc194ba70f483ea56bcaf7fc9c2bd2e88b6d8d20d1
- hfcp-48: https://www.darifta.ps/majles/show.php?id=60
  sha256 as served: 408badbdc82ee22854b2097df0a6b5660867684ec3897c4688a2a2bd0d462519
- hfcp-50-3: https://www.darifta.ps/majles/show.php?id=66
  sha256 as served: 737f6f7e5f7674d156d79b53d365bc409f6555a7764eff29d4f9c58e99d2d4a5
- hfcp-50-5: https://www.darifta.ps/majles/show.php?id=72
  sha256 as served: 6bd731c44ab1d068422bbfa91bd72dae6b0c03bd221b7fcdf92fa959e73a4a26
- hfcp-51-4: https://www.darifta.ps/majles/show.php?id=71
  sha256 as served: 422c7b277db6805abc972a884cb467684aba1cb1309f2f9dcef9147eafcda715
- hfcp-52: https://www.darifta.ps/majles/show.php?id=76
  sha256 as served: 910bf8500cd4be3211bcca059167ced9551a374c3af53bdbe0004e8c972c99d8
- hfcp-53: https://www.darifta.ps/majles/show.php?id=79
  sha256 as served: 37a20418d4bd90f6d5bdd1b24b050911c655d2c1c0f71e02eff56ed55bde4bde
- hfcp-55-1: https://www.darifta.ps/majles/show.php?id=86
  sha256 as served: beb4567efc2f13554d4200efbf6559a13ebd320f038016c99802456d1d1f0e0e
- hfcp-55-2: https://www.darifta.ps/majles/show.php?id=87
  sha256 as served: 70ced217354f9d28af0f5af8f804ee2098d1503e3ba215e3a310e1776ea11a6f
- hfcp-55-3: https://www.darifta.ps/majles/show.php?id=88
  sha256 as served: bce7b94c3bae883bfcabc9c667093f75f919b4a8372bcac2485cbd4deced696f
- hfcp-74: https://www.darifta.ps/majles/show.php?id=146
  sha256 as served: 722495317495bc661119b6c3717031661db1af0b12a7de2b5af84058a4f144cc
- hfcp-79: https://www.darifta.ps/majles/show.php?id=159
  sha256 as served: 099108998f045ce20f48b0c70ab2791fe46c81946924b9173026cc152273b174
- hfcp-83: https://www.darifta.ps/majles/show.php?id=170
  sha256 as served: 28002f472e2682cc21c90a06958d5dd80fdd9c1844f3fab77c74d2c314622f9d
- hfcp-85: https://www.darifta.ps/majles/show.php?id=175
  sha256 as served: 0f6ce487871c8a2159ad09c603e6dfe69b124107861e926dba5e2a27eed5be65
- hfcp-92: https://www.darifta.ps/majles/show.php?id=185
  sha256 as served: 5f68aa3ab2a9651ea7db1d884d1b74e82e131c2172fd650b12a3c3ba3eb19ea9
- hfcp-98: https://www.darifta.ps/majles/show.php?id=194
  sha256 as served: cfbaf9eed7aad31f3dda6f419ade9fcf0605b8740f500d252dac020ef01108b8
- hfcp-99-1: https://www.darifta.ps/majles/show.php?id=195
  sha256 as served: f9ab226675d084183cb9d4fe02462450d4090103b654fa03d100a54f6495a73f
- hfcp-99-2: https://www.darifta.ps/majles/show.php?id=196
  sha256 as served: fca6de4a4569dd18670ca78a345bc98c0f8a5f682f6bff7f810b5445aa27ab45
- hfcp-102: https://www.darifta.ps/majles/show.php?id=199
  sha256 as served: 1264c72a9cb064f4da4c84e6a1a2a0c087923436d9bb1f5dc2654bd9f7f591aa
- hfcp-105: https://www.darifta.ps/majles/show.php?id=204
  sha256 as served: f3406e3e3362c81718b02c2c6a818f3fab164421753a99a6e0f408a669fb90cd
- hfcp-112: https://www.darifta.ps/majles/show.php?id=247
  sha256 as served: 32e2ed9f3623cd6c5f072fb9002ecf3465789d57028799448f196760a3d4acee
- hfcp-114: https://www.darifta.ps/majles/show.php?id=218
  sha256 as served: 574ff1e20fb53eb21020bb8c6919bc2c6e28c88d8ec37a66b38c5b6fce523d34
- hfcp-121: https://www.darifta.ps/majles/show.php?id=278
  sha256 as served: f0a9f521996bd0cbaa1df5078582dedcfdf93932336dcae62e75e7bb7ccc9062
- hfcp-123: https://www.darifta.ps/majles/show.php?id=282
  sha256 as served: 9baddef742a00810e208afe8e24a7d69f0a37b088721a3c90b3c2841a929c93b
- hfcp-128: https://www.darifta.ps/majles/show.php?id=287
  sha256 as served: 0d20cdc55e6507bd9ee0bcf2086e816f7b34ecacc20afe3803b2211bdbfae460
- hfcp-129: https://www.darifta.ps/majles/show.php?id=289
  sha256 as served: b5013c0406d6b7f15462888d8321a50c97e54a76651808b1a297f7097c1b643b
- hfcp-129-3: https://www.darifta.ps/majles/show.php?id=265
  sha256 as served: 31c208bfdec24b1e81440d264983f0ac9e98548db0f87af03a1a27c49e24131d
- hfcp-134: https://www.darifta.ps/majles/show.php?id=241
  sha256 as served: 6de77630c133d7dfef7941800a4ca3e5ced563a0a33efc53bc19db0d22468fae
- hfcp-145: https://www.darifta.ps/majles/show.php?id=238
  sha256 as served: 467731f1836cf2c4c84eabb299dd2f29c42851353aef74003cd36ca30ab33e04
- hfcp-149-1: https://www.darifta.ps/majles/show.php?id=258
  sha256 as served: bac02b63886fc44a253db3ebfb5c4282c3e01b26993a77460ce868bfdce31b28
- hfcp-149-2: https://www.darifta.ps/majles/show.php?id=259
  sha256 as served: df32e6bc37606f10241bc916d456bbcf954f8bd830e7cdf28ced9e8281c9142a
- hfcp-150: https://www.darifta.ps/majles/show.php?id=260
  sha256 as served: 6c39524ded2d3cfb4e29896840547ed1b1bb193d599d8ac2ec8cb0972366bcc1
- hfcp-157: https://www.darifta.ps/majles/show.php?id=268
  sha256 as served: 453f3aab65c99996df89ebc6a5f417662ce18868d2faaa35c5b43f593e61350d
- hfcp-158: https://www.darifta.ps/majles/show.php?id=269
  sha256 as served: 8811214bf578847e37b4cb03734f05607d4c00dd10830138c5aebcc027b4a404
- hfcp-161: https://www.darifta.ps/majles/show.php?id=274
  sha256 as served: 9db9066db5ce115552ba7d01a4e321221d3d0c1a9240d35f633315a38b128c4e
- hfcp-id157: https://www.darifta.ps/majles/show.php?id=157
  sha256 as served: 8689368861888f25a784166ac9288466753e4dc8e162acdfed9647b6bb11b21d
- hfcp-id163: https://www.darifta.ps/majles/show.php?id=163
  sha256 as served: 8707df3d694381b4edc03c6853b0c37a86b2f61f8bd2d8779bb48d08f9609cec
- hfcp-168: https://www.darifta.ps/majles/show.php?id=306
  sha256 as served: c0214df94f423fae08016828796b2fad71df73538bd2578b239c95cb7d66365e
- hfcp-171-1: https://www.darifta.ps/majles/show.php?id=313
  sha256 as served: 80658b78de74298aca2690d269a1bab9df735578f164cbc00238c22b89eb5a14
- hfcp-171-2: https://www.darifta.ps/majles/show.php?id=314
  sha256 as served: 1291279391dff427cee7f289a8777e9164d7d580234fb64b0ab2fa00f353eb2a
- hfcp-172: https://www.darifta.ps/majles/show.php?id=315
  sha256 as served: c091c000bbddcd0c7ba26ad4de2fe91fcdeeeaf8a4a1726ea1bdcc92acae56ec
- hfcp-173: https://www.darifta.ps/majles/show.php?id=316
  sha256 as served: a9e9185e3398168585c63e9f67666a84914030fd53a32e9373fb6a5c1417bcac
- hfcp-175: https://www.darifta.ps/majles/show.php?id=320
  sha256 as served: 6bb30da6bdfff8823f23c98ec829f1178e63f8c8f2b036998c29caded22e39ca
- hfcp-185: https://www.darifta.ps/majles/show.php?id=396
  sha256 as served: 80addcc1c86bf4c649de4c47b014c825d345e82d50b460524c4c2cc9e907d98a
- hfcp-188: https://www.darifta.ps/majles/show.php?id=402
  sha256 as served: 517122928094048fd92e74714439b4796922919afc775165d8fd368915f1bb40
- hfcp-200: https://www.darifta.ps/majles/show.php?id=365
  sha256 as served: 9d0361f3c91063344b898e7aa1bebd5e94eae0712cfa5f90f99e2fb98805b856
- hfcp-201: https://www.darifta.ps/majles/show.php?id=420
  sha256 as served: 1ae60721e7b49c9dc84e18a4b9f4dbbe8a4062371907aee7b96005e1c31cd2d7
- hfcp-207: https://www.darifta.ps/majles/show.php?id=377
  sha256 as served: 51abbe994955754228d31f3fc27d8c794d8dcf29f330a18caa0136b92260a8f7
- hfcp-212: https://www.darifta.ps/majles/show.php?id=429
  sha256 as served: 649a0ed05a87697c11d6e6f2de808fb98b26ba29a1f34a4b1763245b2ecc6ae6
- hfcp-223: https://www.darifta.ps/majles/show.php?id=459
  sha256 as served: 18708c9c8d28211cea3f26f872ac40aacc537443715ee332c1d99ac07144d83a
- hfcp-231: https://www.darifta.ps/majles/show.php?id=473
  sha256 as served: 1c217b6647d637d1592473b313e4bd482022b486d4d6c4c8014ccae2901473cf
- hfcp-233: https://www.darifta.ps/majles/show.php?id=477
  sha256 as served: b22c14f58bc5ab1e3268d71ebf2d4e621d6c203910881a71bfc3d14ddab2dc8e
- hfcp-234: https://www.darifta.ps/majles/show.php?id=480
  sha256 as served: a2f7556678117e875dc94a944bade0246b06e84a618ab83422e2864ceba5206c
- hfcp-237: https://www.darifta.ps/majles/show.php?id=484
  sha256 as served: 4756ea778b85dec7da983b24d4d44211ef00f54df24e39082ba8bb225e70cc8d
- hfcp-list: https://www.darifta.ps/majles/indexmaj.php
  sha256 as served: 16546b78bdb810b300c2c91d16afc094e3aab7c3b255ca56d924768c316e8807
- hfcp-archive: https://www.darifta.ps/main/jenesearcall.php?=%D8%A3%D8%B3%D9%87%D9%85
  sha256 as served: 3810375a063023811b0c6106ba36ff4cdcf6b7b593e7334766a04a03da96ef60
Absent blocks (the sentences the package quotes as its basis):
- The resolutions read state no buffer, grace period or drift sale.
- The resolutions read state no cash-and-receivables ceiling.
- The Council publishes no company list and certifies no company.
