"""Put English translations into the review files.

Reads reviews_data/translations.json (original review text -> English) and, for
every review whose text is in that map, moves the original into
`contentOriginal` and writes the English into `content`.

Safe to rerun: a review that already has `contentOriginal` is matched on that.

Usage:
  python scripts/apply_translations.py [--out reviews_data]
"""

import argparse
import json
import os
import unicodedata
from pathlib import Path


def has_non_latin(text):
    for ch in text or "":
        if ch.isalpha() and ord(ch) > 0x24F:
            if not unicodedata.name(ch, "").startswith("LATIN"):
                return True
    return False


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--out", default="reviews_data")
    args = parser.parse_args()

    out_dir = Path(args.out)
    translations = json.loads(
        (out_dir / "translations.json").read_text(encoding="utf-8")
    )

    for path in sorted(out_dir.glob("*.jsonl")):
        translated = untranslated = 0
        tmp = path.with_suffix(".tmp")
        with path.open(encoding="utf-8") as src, tmp.open("w", encoding="utf-8") as dst:
            for line in src:
                if not line.strip():
                    continue
                record = json.loads(line)
                original = record.get("contentOriginal") or record.get("content") or ""
                english = translations.get(original)
                if english is not None and english != original:
                    record["contentOriginal"] = original
                    record["content"] = english
                    translated += 1
                elif has_non_latin(original):
                    untranslated += 1
                dst.write(json.dumps(record, ensure_ascii=False) + "\n")
        os.replace(tmp, path)
        print(
            "{:<22} translated={} still-non-latin={}".format(
                path.name, translated, untranslated
            )
        )


if __name__ == "__main__":
    main()
