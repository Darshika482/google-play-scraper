"""Fetch every available Google Play review for a fixed list of apps.

Output (default: ./reviews_data):
  <slug>.jsonl   one review per line, exact text, deduplicated by reviewId
  SUMMARY.md     per-app counts, rating split and date range

Reruns are safe: reviews already on disk are kept and only new ones are added.

Usage:
  python scripts/fetch_competitor_reviews.py
  python scripts/fetch_competitor_reviews.py --langs en hi --country in --out reviews_data
"""

import argparse
import json
import re
import sys
import time
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from google_play_scraper import Sort, reviews  # noqa: E402

APPS = {
    "Vyapar": "in.android.vyapar",
    "Swipe": "in.swipe.app",
    "BUSY": "in.busy.app",
    "MargBooks": "com.margbooks",
    "Zoho Books": "com.zoho.books",
    "Khatabook": "com.vaibhavkalpe.android.khatabook",
    "OkCredit": "in.okcredit.merchant",
    "Marg eRetail": "com.marg.id4678986401325",
    "SalaryBox": "in.product.salary",
    "mazu by BUSY": "in_.mazu.app",
}

PAGE_SIZE = 200  # Google Play returns at most ~200 reviews per request
EMPTY_PAGE_RETRIES = 3


def slugify(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def to_record(review, app_name, app_id, lang):
    record = dict(review)
    for key in ("at", "repliedAt"):
        if record.get(key) is not None:
            record[key] = record[key].isoformat()
    record.pop("userImage", None)
    record.update({"app": app_name, "appId": app_id, "lang": lang})
    return record


def load_seen(path):
    seen = set()
    if path.exists():
        with path.open(encoding="utf-8") as fh:
            for line in fh:
                if line.strip():
                    seen.add(json.loads(line)["reviewId"])
    return seen


def fetch_app(app_name, app_id, langs, country, out_dir, pause):
    path = out_dir / (slugify(app_name) + ".jsonl")
    seen = load_seen(path)
    added = 0
    with path.open("a", encoding="utf-8") as fh:
        for lang in langs:
            token = None
            empty_streak = 0
            while True:
                previous = token
                batch, token = reviews(
                    app_id,
                    lang=lang,
                    country=country,
                    sort=Sort.NEWEST,
                    count=PAGE_SIZE,
                    continuation_token=token,
                )
                new = [r for r in batch if r["reviewId"] not in seen]
                for review in new:
                    seen.add(review["reviewId"])
                    fh.write(
                        json.dumps(
                            to_record(review, app_name, app_id, lang),
                            ensure_ascii=False,
                        )
                        + "\n"
                    )
                fh.flush()
                added += len(new)
                print(
                    "{:<14} lang={} total={} (+{})".format(
                        app_name, lang, len(seen), len(new)
                    ),
                    flush=True,
                )
                if token.token is None:
                    # The library also clears the token when a request fails,
                    # so an empty page is retried from the previous token
                    # before the language is treated as finished.
                    if batch or empty_streak >= EMPTY_PAGE_RETRIES:
                        break
                    empty_streak += 1
                    token = previous
                    time.sleep(5 * empty_streak)
                    continue
                empty_streak = 0
                if pause:
                    time.sleep(pause)
    return len(seen), added


def write_summary(out_dir):
    lines = [
        "# Google Play reviews",
        "",
        "| App | Package | Reviews | 1★ | 2★ | 3★ | 4★ | 5★ | Oldest | Newest | File |",
        "|---|---|---:|---:|---:|---:|---:|---:|---|---|---|",
    ]
    for app_name, app_id in APPS.items():
        path = out_dir / (slugify(app_name) + ".jsonl")
        scores, dates = Counter(), []
        if path.exists():
            with path.open(encoding="utf-8") as fh:
                for line in fh:
                    if not line.strip():
                        continue
                    record = json.loads(line)
                    scores[record.get("score")] += 1
                    if record.get("at"):
                        dates.append(record["at"][:10])
        lines.append(
            "| {} | `{}` | {} | {} | {} | {} | {} | {} | {} | {} | `{}` |".format(
                app_name,
                app_id,
                sum(scores.values()),
                *[scores[s] for s in (1, 2, 3, 4, 5)],
                min(dates) if dates else "-",
                max(dates) if dates else "-",
                path.name,
            )
        )
    lines += [
        "",
        "Each `.jsonl` line is one review with the exact text Google Play returned:",
        "`reviewId, userName, content, score, thumbsUpCount, reviewCreatedVersion, at,",
        "replyContent, repliedAt, appVersion, app, appId, lang, contentOriginal`.",
        "",
        "Counts are written reviews only. The rating total on a Play Store listing",
        "is larger because it includes star ratings left without any text.",
        "",
        "Reviews written in a non-Latin script are machine-translated to English by",
        "`scripts/apply_translations.py`: `content` holds the English and",
        "`contentOriginal` the text exactly as posted.",
        "",
    ]
    (out_dir / "SUMMARY.md").write_text("\n".join(lines), encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--langs", nargs="+", default=["en", "hi"])
    parser.add_argument("--country", default="in")
    parser.add_argument("--out", default="reviews_data")
    parser.add_argument("--pause", type=float, default=0.3, help="seconds between pages")
    parser.add_argument("--only", nargs="+", help="app names to fetch (default: all)")
    args = parser.parse_args()

    out_dir = Path(args.out)
    out_dir.mkdir(parents=True, exist_ok=True)

    failed = []
    for app_name, app_id in APPS.items():
        if args.only and app_name not in args.only:
            continue
        total, added = fetch_app(
            app_name, app_id, args.langs, args.country, out_dir, args.pause
        )
        print("== {}: {} reviews on disk ({} new)".format(app_name, total, added))
        if total == 0:
            failed.append(app_name)

    write_summary(out_dir)
    if failed:
        print("No reviews fetched for: " + ", ".join(failed), file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
