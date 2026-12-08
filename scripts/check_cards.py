#!/usr/bin/env python3
"""Check a list of use-case cards (CSV or JSON) for NDA leaks and weak outcomes.

Usage:
    python check_cards.py cards.csv --deny deny-list.txt
    python check_cards.py cards.json --deny deny-list.txt

Card fields: id, title, industry, descriptor, problem, built, outcome, stack, year.
Mandatory: title, industry, problem, built, outcome.

Checks per card: mandatory fields, industry from the fixed list, a number in the
outcome, a baseline in the outcome, vague outcome wording, leaked names from the
deny-list, legal suffixes, website domains, exact dates, descriptor wording, stack
length, card length, banned words, AI tool names and dashes. Across cards: duplicate
titles.

The deny-list is one term per line. Blank lines and lines starting with # are ignored.
Exit code is always 0. The report prints OK, WARN and FAIL lines and a score.
Score: OK counts 1, WARN counts 0.5, FAIL counts 0, divided by all checks.
"""
import argparse
import csv
import json
import os
import re

INDUSTRIES = ["Automotive", "Banking", "Energy", "Healthcare", "Insurance", "Logistics",
              "Manufacturing", "Pharmaceuticals", "Public sector", "Rail", "Retail", "Telecom"]
MANDATORY = ["title", "industry", "problem", "built", "outcome"]
VAGUE = ["improved efficiency", "efficiency", "better", "significantly", "enhanced",
         "streamlined", "faster", "more accurate", "greater visibility", "increased productivity",
         "happier", "seamless", "great results", "positive impact"]
BASELINE_WORDS = ["from", "down", "up", "vs", "versus", "before", "baseline", "over", "reduced",
                  "increased", "cut", "fell", "rose", "grew"]
BANNED = ["delve", "seamless", "seamlessly", "robust", "leverage", "elevate", "unlock",
          "game-changer", "cutting-edge", "synergy", "holistic", "world-class",
          "best-in-class", "next-generation", "revolutionary", "empower", "transformative"]
AI_TOOLS = ["chatgpt", "openai", "claude", "anthropic", "codex", "copilot", "gemini",
            "midjourney"]
LEGAL = r"\b(Ltd|Limited|Inc|Incorporated|Pvt|LLC|LLP|GmbH|Corp|Corporation|PLC|Pte)\b\.?"
DOMAIN = r"\b[\w-]+\.(com|io|in|co|net|org|de|uk|eu|ai)\b"
MONTHS = "January|February|March|April|May|June|July|August|September|October|November|December"
DATE = (r"\b\d{1,2}[/.]\d{1,2}[/.]\d{2,4}\b|\b\d{1,2}\s+(" + MONTHS + r")\s+\d{4}\b"
        r"|\b(" + MONTHS + r")\s+\d{1,2},?\s+\d{4}\b")
DASHES = ("\u2013", "\u2014")  # en dash, em dash, written as escapes on purpose


def load_cards(path):
    with open(path, encoding="utf-8-sig", newline="") as fh:
        if path.lower().endswith(".json"):
            data = json.load(fh)
            if isinstance(data, dict):
                data = data.get("cards", [])
            return [{str(k).strip().lower(): v for k, v in c.items()} for c in data]
        reader = csv.DictReader(fh)
        return [{(k or "").strip().lower(): (v or "").strip() for k, v in row.items()}
                for row in reader]


def load_deny(path):
    terms = []
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            s = line.strip()
            if s and not s.startswith("#"):
                terms.append(s)
    return terms


def card_text(card):
    parts = []
    for v in card.values():
        if isinstance(v, list):
            parts.extend(str(x) for x in v)
        else:
            parts.append(str(v))
    return " ".join(parts)


def find_words(text, words):
    return [w for w in words
            if re.search(r"(?<![\w-])" + re.escape(w) + r"(?![\w-])", text, re.I)]


def check_card(card, label, deny):
    res = []

    def add(status, msg):
        res.append((status, f"{label}: {msg}"))

    for field in MANDATORY:
        if not str(card.get(field, "")).strip():
            add("FAIL", f"missing {field}")

    industry = str(card.get("industry", "")).strip()
    if industry and industry not in INDUSTRIES:
        add("WARN", f'industry "{industry}" is not on the fixed list')

    outcome = str(card.get("outcome", "")).strip()
    if outcome:
        if not re.search(r"\d", outcome):
            add("FAIL", "outcome has no number")
            for w in find_words(outcome, VAGUE):
                add("FAIL", f'vague outcome wording "{w}" without a number')
        else:
            add("OK", "outcome carries a number")
            if not find_words(outcome, BASELINE_WORDS):
                add("WARN", "outcome has no baseline (from, down, vs, before)")
            for w in find_words(outcome, VAGUE):
                add("WARN", f'vague word "{w}" in outcome, check the number carries the claim')

    text = card_text(card)

    leaks = [t for t in deny if re.search(r"(?<![\w])" + re.escape(t) + r"(?![\w])", text, re.I)]
    for t in leaks:
        add("FAIL", f'deny-list term found: "{t}"')
    if not leaks and deny:
        add("OK", "no deny-list terms")
    if re.search(LEGAL, text):
        add("FAIL", "legal suffix found (Ltd, Inc, Pvt, LLC and similar)")
    if re.search(DOMAIN, text, re.I):
        add("FAIL", "website domain found")
    if re.search(DATE, text):
        add("WARN", "exact date found, use the year only")

    descriptor = str(card.get("descriptor", "")).strip()
    if descriptor and not re.match(r"^(a|an|one)\s", descriptor, re.I):
        add("WARN", 'descriptor should start with "a", "an" or "one"')

    stack = [s for s in re.split(r"[;,]", str(card.get("stack", ""))) if s.strip()]
    if not stack:
        add("WARN", "stack is empty")
    elif len(stack) > 6:
        add("WARN", f"stack has {len(stack)} items, keep to six")

    words = len(text.split())
    if words < 40 or words > 130:
        add("WARN", f"card is {words} words, aim for 40 to 130")

    banned = find_words(text, BANNED)
    for w in banned:
        add("WARN", f'banned word "{w}"')
    for t in find_words(text, AI_TOOLS):
        add("FAIL", f'names an AI tool or maker: "{t}"')
    if any(d in text for d in DASHES):
        add("FAIL", "en or em dash found, use commas, colons or full stops")
    return res


def run(cards, deny):
    res = []
    if not cards:
        res.append(("FAIL", "no cards found"))
        return res
    res.append(("OK", f"{len(cards)} cards loaded"))
    seen = {}
    for i, card in enumerate(cards, 1):
        label = str(card.get("title", "")).strip() or f"card {i}"
        res.extend(check_card(card, label, deny))
        key = re.sub(r"\s+", " ", str(card.get("title", "")).strip().lower())
        if key:
            seen.setdefault(key, []).append(label)
    dupes = [labels for labels in seen.values() if len(labels) > 1]
    for labels in dupes:
        res.append(("FAIL", f'duplicate title across {len(labels)} cards: "{labels[0]}"'))
    if not dupes:
        res.append(("OK", "no duplicate titles"))
    return res


def score(res):
    total = len(res)
    if not total:
        return 0
    ok = sum(1 for s, _ in res if s == "OK")
    warn = sum(1 for s, _ in res if s == "WARN")
    return round(100 * (ok + 0.5 * warn) / total)


def main():
    ap = argparse.ArgumentParser(description="Check use-case cards (CSV or JSON) for NDA leaks, "
                                 "missing or vague outcomes and duplicate titles.")
    ap.add_argument("cards", help="path to cards.csv or cards.json")
    ap.add_argument("--deny", help="path to the deny-list text file, one term per line")
    args = ap.parse_args()
    try:
        cards = load_cards(args.cards)
    except (OSError, ValueError, AttributeError, csv.Error) as exc:
        print(f"Could not read {args.cards}: {exc}")
        print("Score: 0/100")
        return 0

    deny = []
    if args.deny:
        try:
            deny = load_deny(args.deny)
        except OSError as exc:
            print(f"Could not read deny-list {args.deny}: {exc}")
            print()
    res = run(cards, deny)
    if not args.deny:
        res.append(("WARN", "no --deny list given, leak scan on names skipped"))

    print(f"Use-case card check: {os.path.basename(args.cards)}")
    print()
    for status, msg in res:
        print(f"[{status:<4}] {msg}")
    ok = sum(1 for s, _ in res if s == "OK")
    warn = sum(1 for s, _ in res if s == "WARN")
    fail = sum(1 for s, _ in res if s == "FAIL")
    print()
    print(f"OK {ok}  WARN {warn}  FAIL {fail}  of {len(res)} checks")
    print(f"Score: {score(res)}/100")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
