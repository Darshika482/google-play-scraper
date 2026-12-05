# Google Play reviews

| App | Package | Reviews | 1★ | 2★ | 3★ | 4★ | 5★ | Oldest | Newest | File |
|---|---|---:|---:|---:|---:|---:|---:|---|---|---|
| Vyapar | `in.android.vyapar` | 58274 | 2849 | 727 | 1906 | 5850 | 46942 | 2015-12-11 | 2026-12-03 | `vyapar.jsonl` |
| Swipe | `in.swipe.app` | 3444 | 220 | 30 | 65 | 279 | 2850 | 2021-06-25 | 2026-12-03 | `swipe.jsonl` |
| BUSY | `in.busy.app` | 578 | 186 | 42 | 39 | 44 | 267 | 2023-01-08 | 2026-12-02 | `busy.jsonl` |
| MargBooks | `com.margbooks` | 558 | 225 | 14 | 7 | 19 | 293 | 2021-06-12 | 2026-12-01 | `margbooks.jsonl` |
| Zoho Books | `com.zoho.books` | 4491 | 256 | 86 | 206 | 650 | 3293 | 2014-02-01 | 2026-12-02 | `zoho-books.jsonl` |
| Khatabook | `com.vaibhavkalpe.android.khatabook` | 182316 | 10755 | 2302 | 5792 | 16131 | 147336 | 2016-10-27 | 2026-12-03 | `khatabook.jsonl` |
| OkCredit | `in.okcredit.merchant` | 162197 | 8151 | 1628 | 3569 | 9457 | 139392 | 2017-09-26 | 2026-12-03 | `okcredit.jsonl` |
| Marg eRetail | `com.marg.id4678986401325` | 1329 | 236 | 52 | 92 | 157 | 792 | 2016-04-15 | 2026-11-24 | `marg-eretail.jsonl` |
| SalaryBox | `in.product.salary` | 5166 | 1179 | 103 | 157 | 295 | 3432 | 2020-02-15 | 2026-12-03 | `salarybox.jsonl` |
| mazu by BUSY | `in_.mazu.app` | 22 | 2 | 0 | 0 | 0 | 20 | 2025-07-27 | 2026-10-23 | `mazu-by-busy.jsonl` |

Each `.jsonl` line is one review with the exact text Google Play returned:
`reviewId, userName, content, score, thumbsUpCount, reviewCreatedVersion, at,
replyContent, repliedAt, appVersion, app, appId, lang, contentOriginal`.

Counts are written reviews only. The rating total on a Play Store listing
is larger because it includes star ratings left without any text.

Reviews written in a non-Latin script are machine-translated to English by
`scripts/apply_translations.py`: `content` holds the English and
`contentOriginal` the text exactly as posted.
