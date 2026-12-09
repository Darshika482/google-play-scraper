"""Sort reviews into feature categories by keyword.

Reads reviews_data/*.jsonl and writes reviews_data/categories/NN_<name>.csv,
one file per category, plus INDEX.md with counts. A review that mentions
several feature areas appears in every matching file.

Matching is on the English/Hinglish review text (`content`), case-insensitive.

Usage:
  python scripts/categorize_reviews.py [--data reviews_data]
"""

import argparse
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from fetch_competitor_reviews import APPS, slugify  # noqa: E402

# Phrases removed before matching because they use a category word in an
# unrelated sense (support desk, buying the subscription, the app's own name).
NOISE = [
    r"customer[\s-]*(care|support|service|servise|executive|helpline|help|team|success)\w*",
    r"in[\s-]?app purchases?",
    r"purchas(e|ed|ing)\s+(of\s+)?((the|a|an|this|your|ur|their|its|my|any|new|full|paid|yearly|annual|monthly|one|1)\s+)*"
    r"(premium|plans?|subscription|licen[sc]e|app|application|software|package|pack|version|gold|silver|platinum|membership|year|renewal|it)\b",
    r"ok\s?credit\w*",
    r"khata\s?book\w*",
    r"salary\s?box\w*",
    r"third[\s-]?part(y|ies)",
    r"(nice|good|great|best|helpful|supportive|support|polite|rude|cooperative|co-operative|service|care|technical|sales|company|your|ur|their|vyapar|khatabook|kind|excellent)\s+staffs?",
    r"staffs?\s+(is|are|was|were|r)\s+(also\s+|so\s+|very\s+|really\s+|too\s+)*(helpful|good|nice|supportive|polite|rude|cooperative|co-operative|kind|excellent|great|best|humble|friendly|worst|bad|useless)",
    r"users?[\s-]*friendl\w*",
    r"good product|nice product|best product|great product|excellent product|this product|useful product|product is|your product",
]

CATEGORIES = [
    (
        "parties",
        "Parties (customers, suppliers, ledgers)",
        [
            r"part(y|ies|y's)", r"customers?", r"suppliers?", r"vendors?", r"clients?",
            r"ledgers?", r"debtors?", r"creditors?", r"contacts?", r"grahak\w*", r"graahak\w*",
            r"dealers?", r"distributors?", r"wholesalers?", r"retailers?", r"buyers?", r"sellers?",
        ],
    ),
    (
        "items-inventory",
        "Items and inventory",
        [
            r"items?", r"inventor(y|ies)", r"stocks?", r"bar\s?codes?", r"godowns?",
            r"warehouses?", r"batch(es)?", r"expiry", r"sku", r"hsn", r"products", r"maal",
            r"product\s+(list|name|code|details?|images?|photos?|wise|entry|master|categor\w+|price|rate)",
            r"(add|adding|added|new|my|all|each|every|per)\s+products?", r"serial\s+(no|number)s?",
            r"units?\s+(of\s+)?(measure\w*|conversion)", r"price\s?list", r"mrp", r"catalog(ue)?s?",
        ],
    ),
    (
        "sales-billing",
        "Sales and billing",
        [
            r"sales?", r"selling", r"sold", r"invoic\w*", r"bills?", r"billing", r"quotations?", r"quotes?",
            r"estimates?", r"pro\s?forma", r"challans?", r"chalan\w*", r"sales?\s+orders?", r"credit\s+notes?",
            r"sales?\s+returns?", r"pos", r"point of sale", r"bikri", r"cash\s?memo",
        ],
    ),
    (
        "purchase",
        "Purchase",
        [
            r"purchas\w*", r"kharid\w*", r"khareed\w*", r"debit\s+notes?", r"purchase\s+(order|return|bill|entry)s?",
            r"\bpo\b", r"procure\w*",
        ],
    ),
    (
        "payments-dues",
        "Payments and dues",
        [
            r"payments?", r"dues?", r"outstanding\w*", r"receivables?", r"payables?", r"reminders?",
            r"udh?aar\w*", r"udhar\w*", r"udhari", r"balances?", r"collections?", r"recover\w*", r"pending",
            r"baa?ki", r"bakaya", r"len\s?den", r"lena\s?dena", r"vasool\w*", r"vasuli", r"wasool\w*",
            r"upi", r"receipts?", r"credit", r"debit", r"settle\w*", r"instal?l?ments?", r"emi",
            r"paid", r"unpaid", r"hisab", r"hisaab", r"borrow\w*", r"lend\w*", r"qr\s?codes?",
        ],
    ),
    (
        "expenses",
        "Expenses",
        [
            r"expens(e|es|ed|is)?", r"expences?", r"kharch\w*", r"kharcha", r"petty\s+cash", r"expenditures?",
            r"overheads?", r"cash\s?book", r"cash\s+in\s+hand", r"income\s+(and|&)\s+expens\w*",
        ],
    ),
    (
        "salary",
        "Salary, staff and attendance",
        [
            r"salar(y|ies)", r"payrolls?", r"pay\s?slips?", r"wages?", r"attendance\w*", r"attendence\w*",
            r"staffs?", r"employees?", r"over\s?time", r"pagar", r"tankh?wah", r"tankha", r"vetan",
            r"haa?[jz]i?ri", r"leaves?\s+(management|record|balance|apply|approval)", r"punch\s?(in|out)",
            r"advance\s+(salary|payment to staff)", r"pf", r"esi", r"shifts?", r"biometric",
        ],
    ),
    (
        "users-roles",
        "Users and roles",
        [
            r"multi[\s-]?users?", r"multiple\s+(users?|logins?|devices?|phones?|mobiles?|persons?|people|staff)",
            r"user\s+(roles?|rights?|access|management|permissions?|wise|login|id)s?", r"(staff|employee)\s+roles?", r"roles?\s+(based|wise|management|permissions?)",
            r"(staff|employee|partner|accountant|ca|salesman|manager)\s+(access|login|permissions?|rights?)",
            r"sub[\s-]?users?", r"(add|adding|another|second|other|extra|more)\s+users?",
            r"multi[\s-]?(device|login|firm|compan(y|ies)|business(es)?)s?", r"admins?", r"access\s+(control|rights?|level)s?",
            r"(two|2|three|3|both|different|many|several)\s+(devices?|phones?|mobiles?|users?|logins?)",
            r"share\s+(access|business|account|book)", r"permissions?\s+(for|to)\s+(staff|users?|employees?)",
            r"same\s+account\s+(on|in)", r"sync\w*",
        ],
    ),
    (
        "eway-bills",
        "E-way bills",
        [
            r"e[\s-]?way\s?bills?", r"eway\w*", r"way\s?bills?", r"e[\s-]?way", r"transport(er|ation)?\s+(details?|bill|id)",
        ],
    ),
    (
        "karigar-jobwork",
        "Karigar, job work and workers",
        [
            r"kaa?rig[ae]r\w*", r"job[\s-]?work\w*", r"workers?", r"labou?rs?", r"labou?rers?", r"ma[zj]door\w*",
            r"ma[zj]dur\w*", r"manufactur\w*", r"production", r"bill of materials?", r"bom", r"contractors?",
            r"piece\s?(rate|work)", r"tailors?", r"artisans?", r"work\s+orders?", r"job\s+(card|sheet|order)s?",
            r"raw\s+materials?", r"assembl\w*", r"daily\s+wage\w*", r"thekedar\w*", r"mistri\w*", r"mistry",
        ],
    ),
    (
        "gst-einvoice",
        "GST and e-invoice",
        [
            r"gst\w*", r"e[\s-]?invoic\w*", r"irn", r"[cis]gst", r"tax\s+invoice\w*", r"tax(es)?", r"tds", r"tcs",
            r"hsn", r"composition", r"input\s+credit", r"itc", r"returns?\s+fil\w+", r"fil\w+\s+returns?",
            r"vat", r"cess",
        ],
    ),
    (
        "print-export",
        "Bill printout and export",
        [
            r"print\w*", r"pdfs?", r"export\w*", r"excel", r"xlsx?", r"csv", r"thermal", r"bluetooth",
            r"a4", r"a5", r"templates?", r"letter\s?heads?", r"(invoice|bill)\s+(format|theme|design|layout|size|copy)s?",
            r"download\w*\s+(the\s+|my\s+|all\s+)?(reports?|bills?|invoices?|statements?|pdfs?|data|ledgers?)",
            r"(reports?|bills?|invoices?|statements?|ledgers?)\s+download\w*", r"hard\s?cop(y|ies)",
            r"tally\s+(export|import|integration|sync|data|format)\w*", r"(export|import)\w*\s+(to|from|in|into)\s+tally",
            r"import(s|ed|ing)?", r"2\s?inch|3\s?inch|58\s?mm|80\s?mm", r"watermarks?", r"logo",
        ],
    ),
    (
        "whatsapp-social",
        "WhatsApp, Telegram and social media",
        [
            r"whats\s?app\w*", r"whats\s?up\w*", r"wats\s?app\w*", r"watsup\w*", r"whtsapp\w*", r"wh?atsaap\w*",
            r"telegram\w*", r"face\s?book\w*", r"insta(gram)?", r"social\s+media", r"you\s?tube\w*",
            r"twitter", r"linked\s?in", r"sms", r"messages?\s+(to|sent|send|goes|go)", r"e?mails?",
            r"gmail", r"shar(e|ed|ing)\s+(on|via|through|to|with|by)", r"online\s+store", r"greeting\w*",
            r"business\s+cards?",
        ],
    ),
]

COLUMNS = [
    "app", "score", "date", "content", "matched", "thumbsUpCount", "appVersion",
    "replyContent", "userName", "lang", "translated", "contentOriginal", "reviewId",
]


def compile_patterns():
    noise = re.compile("|".join(NOISE), re.I)
    compiled = []
    for slug, title, words in CATEGORIES:
        compiled.append((slug, title, re.compile(r"\b(?:" + "|".join(words) + r")\b", re.I)))
    return noise, compiled


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--data", default="reviews_data")
    args = parser.parse_args()

    data = Path(args.data)
    out = data / "categories"
    out.mkdir(exist_ok=True)
    noise, compiled = compile_patterns()

    files, writers = [], []
    for index, (slug, _title, _rx) in enumerate(compiled, 1):
        fh = (out / "{:02d}_{}.csv".format(index, slug)).open(
            "w", newline="", encoding="utf-8-sig"
        )
        writer = csv.writer(fh)
        writer.writerow(COLUMNS)
        files.append(fh)
        writers.append(writer)

    counts = [Counter() for _ in compiled]
    totals = Counter()
    any_match = Counter()

    for app_name in APPS:
        rows = []
        with (data / (slugify(app_name) + ".jsonl")).open(encoding="utf-8") as fh:
            for line in fh:
                if line.strip():
                    rows.append(json.loads(line))
        rows.sort(key=lambda r: r.get("at") or "", reverse=True)
        for r in rows:
            totals[app_name] += 1
            text = noise.sub(" ", r.get("content") or "")
            hit = False
            for i, (_slug, _title, rx) in enumerate(compiled):
                found = sorted({m.group(0).lower() for m in rx.finditer(text)})
                if not found:
                    continue
                hit = True
                counts[i][app_name] += 1
                writers[i].writerow([
                    r["app"], r["score"], (r.get("at") or "")[:19].replace("T", " "),
                    r.get("content") or "", ", ".join(found), r.get("thumbsUpCount"),
                    r.get("appVersion") or "", r.get("replyContent") or "",
                    r.get("userName") or "", r["lang"],
                    "yes" if "contentOriginal" in r else "no",
                    r.get("contentOriginal") or "", r["reviewId"],
                ])
            if hit:
                any_match[app_name] += 1

    for fh in files:
        fh.close()

    apps = list(APPS)
    lines = [
        "# Reviews by feature category",
        "",
        "Keyword-sorted from {:,} reviews. A review appears in every category it".format(sum(totals.values())),
        "mentions, so rows add up to more than the number of reviews.",
        "",
        "| # | Category | File | Total | " + " | ".join(apps) + " |",
        "|---|---|---|---:|" + "---:|" * len(apps),
    ]
    for i, (slug, title, _rx) in enumerate(compiled):
        lines.append("| {} | {} | `{:02d}_{}.csv` | {:,} | {} |".format(
            i + 1, title, i + 1, slug, sum(counts[i].values()),
            " | ".join("{:,}".format(counts[i][a]) for a in apps),
        ))
    lines.append("| | In at least one category | | {:,} | {} |".format(
        sum(any_match.values()), " | ".join("{:,}".format(any_match[a]) for a in apps)))
    lines.append("| | All reviews | | {:,} | {} |".format(
        sum(totals.values()), " | ".join("{:,}".format(totals[a]) for a in apps)))
    lines += [
        "",
        "The `matched` column in each file shows the words that put the review there.",
        "",
    ]
    (out / "INDEX.md").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
