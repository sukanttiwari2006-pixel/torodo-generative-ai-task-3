"""QA checker for localised SMS templates (Jalrekha River Ferries, fictional).

Usage (from the repository folder):

    python tools/check_sms.py --lang hi \
        --source source/sms_templates_en_fixed.csv \
        --glossary glossary_filled.csv \
        --translations translations.csv \
        --out qa_report.md

Try it first on the worked example:

    python tools/check_sms.py --lang hi --source examples/source_example.csv \
        --glossary examples/glossary_example_hi.csv \
        --translations examples/translations_example_hi.csv --out examples/qa_report_example.md

Hard checks (each one must pass for every template):
  source     the source file is clean: unique ids, known placeholders, balanced braces, no emoji
  coverage   exactly one translation row per source template, mt_raw and final both filled in
  placeholders  the final text has exactly the same {placeholders} as the English text
  numbers    every number written in the English text (outside placeholders) appears in the final text
  digits     only 0-9 digits are used (no script digits)
  keep_latin keep_latin glossary terms appear unchanged
  glossary   translate/transliterate glossary terms use your target wording (one of the | options)
  script     most letters are in the script of the chosen language
  emoji      no emoji or pictographs
  length     after filling placeholders with their longest sample value, the SMS fits its budget:
             priority high or normal: at most 2 SMS parts; low: at most 3 parts

Warnings (reported, not failures): final identical to mt_raw, very large edits.

The checker reads CSV files as UTF-8. Save from Google Sheets or LibreOffice with UTF-8.
Uses only the Python standard library. Exit code 0 means no hard failures.
"""
import argparse
import csv
import datetime as dt
import json
import math
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

VERSION = "1.0"
ROOT = Path(__file__).resolve().parent.parent

SCRIPTS = {  # language code -> (script name, Unicode block start, end)
    "as": ("Bengali-Assamese", 0x0980, 0x09FF), "bn": ("Bengali-Assamese", 0x0980, 0x09FF),
    "gu": ("Gujarati", 0x0A80, 0x0AFF), "hi": ("Devanagari", 0x0900, 0x097F),
    "kn": ("Kannada", 0x0C80, 0x0CFF), "kok": ("Devanagari", 0x0900, 0x097F),
    "mai": ("Devanagari", 0x0900, 0x097F), "ml": ("Malayalam", 0x0D00, 0x0D7F),
    "mr": ("Devanagari", 0x0900, 0x097F), "or": ("Odia", 0x0B00, 0x0B7F),
    "pa": ("Gurmukhi", 0x0A00, 0x0A7F), "ta": ("Tamil", 0x0B80, 0x0BFF),
    "te": ("Telugu", 0x0C00, 0x0C7F), "ur": ("Arabic (Urdu)", 0x0600, 0x06FF),
}
BUDGET = {"high": 2, "normal": 2, "low": 3}
CATEGORIES = {"delay", "suspension", "restriction", "hold", "pass", "fare", "lost_found", "timetable",
              "safety", "service"}
GSM_BASIC = set("@£$¥èéùìòÇ\nØø\rÅåΔ_ΦΓΛΩΠΨΣΘΞÆæßÉ !\"#¤%&'()*+,-./0123456789:;<=>?¡"
                "ABCDEFGHIJKLMNOPQRSTUVWXYZÄÖÑÜ§¿abcdefghijklmnopqrstuvwxyzäöñüà")
GSM_EXT = set("^{}\\[~]|€")
PH_RE = re.compile(r"\{([a-z_]+)\}")
NUM_RE = re.compile(r"\d+(?:[:.,]\d+)*")


# ----------------------------------------------------------------- helpers
def read_csv(path, required):
    try:
        with open(path, newline="", encoding="utf-8-sig") as fh:
            rows = list(csv.DictReader(fh))
    except UnicodeDecodeError:
        sys.exit(f"{path} is not UTF-8. Download it again from Google Sheets or LibreOffice as UTF-8 CSV.")
    except FileNotFoundError:
        sys.exit(f"File not found: {path}")
    if rows:
        missing = [c for c in required if c not in rows[0]]
        if missing:
            sys.exit(f"{path} is missing column(s): {', '.join(missing)}")
    return [{k: (v or "") for k, v in r.items() if k is not None} for r in rows]


def is_emoji(ch):
    cp = ord(ch)
    return cp > 0xFFFF or 0x2600 <= cp <= 0x27BF or cp in (0xFE0F, 0x200D, 0x2B50, 0x2B06, 0x2B07)


def brace_problems(text):
    stripped = PH_RE.sub("", text)
    return "{" in stripped or "}" in stripped


def sms_parts(text):
    """Return (encoding, units, parts) the way an SMS gateway counts them."""
    if all(c in GSM_BASIC or c in GSM_EXT for c in text):
        units = sum(2 if c in GSM_EXT else 1 for c in text)
        return "GSM-7", units, 1 if units <= 160 else math.ceil(units / 153)
    units = len(text.encode("utf-16-le")) // 2
    return "UCS-2", units, 1 if units <= 70 else math.ceil(units / 67)


def term_variants(term):
    term = term.strip()
    words = term.split(" ")
    last = words[-1]
    forms = {last, last + "s", last + "es"}
    if last.endswith("y"):
        forms.add(last[:-1] + "ies")
    return [" ".join(words[:-1] + [f]) for f in forms]


def term_in(term, text):
    for v in term_variants(term):
        if re.search(r"(?<![A-Za-z])" + re.escape(v) + r"(?![A-Za-z])", text, flags=re.IGNORECASE):
            return True
    return False


def levenshtein(a, b):
    if a == b:
        return 0
    if len(a) < len(b):
        a, b = b, a
    prev = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        cur = [i]
        for j, cb in enumerate(b, 1):
            cur.append(min(prev[j] + 1, cur[j - 1] + 1, prev[j - 1] + (ca != cb)))
        prev = cur
    return prev[-1]


# ------------------------------------------------------------------ checks
def lint_source(rows, samples):
    problems = []
    seen = Counter(r["template_id"].strip() for r in rows)
    for tid, n in seen.items():
        if n > 1:
            problems.append(f"{tid}: id used {n} times")
    for r in rows:
        tid, text = r["template_id"].strip(), r["text_en"]
        if not tid:
            problems.append("a row has no template_id")
        if r["category"].strip() not in CATEGORIES:
            problems.append(f"{tid}: unknown category '{r['category']}'")
        if r["priority"].strip() not in BUDGET:
            problems.append(f"{tid}: unknown priority '{r['priority']}'")
        for name in PH_RE.findall(text):
            if name not in samples:
                problems.append(f"{tid}: unknown placeholder {{{name}}}")
        if brace_problems(text):
            problems.append(f"{tid}: broken brace")
        if any(is_emoji(c) for c in text):
            problems.append(f"{tid}: emoji in source text")
    return problems


def load_glossary(rows):
    terms, problems = [], []
    seen = {}
    for r in rows:
        raw = r["term_en"]
        term = raw.strip()
        key = term.lower()
        if raw != term:
            problems.append(f"glossary: '{raw}' has extra spaces")
        if key in seen:
            problems.append(f"glossary: '{term}' appears more than once (rows {seen[key]} and {len(terms) + 2})")
            continue
        seen[key] = len(terms) + 2
        rule = r["rule"].strip()
        target = r.get("target", "").strip()
        if rule not in ("keep_latin", "translate", "transliterate"):
            problems.append(f"glossary: '{term}' has unknown rule '{rule}'")
        if rule != "keep_latin" and not target:
            problems.append(f"glossary: '{term}' has no target wording")
        applies = {c.strip() for c in r.get("applies_to", "").split(",") if c.strip()}
        options = [term] if rule == "keep_latin" else [o.strip() for o in target.split("|") if o.strip()]
        terms.append({"term": term, "rule": rule, "applies": applies, "options": options})
    return terms, problems


def check_row(src, tr, terms, samples, lang):
    """Return (problems, warnings, info) for one template."""
    problems, warnings = [], []
    en, final, raw = src["text_en"], tr["final"].strip(), tr["mt_raw"].strip()
    if not raw:
        problems.append("coverage: mt_raw is empty")
    if not final:
        return ["coverage: final is empty"], warnings, {}
    if Counter(PH_RE.findall(en)) != Counter(PH_RE.findall(final)):
        problems.append(f"placeholders: expected {sorted(PH_RE.findall(en))}, found {sorted(PH_RE.findall(final))}")
    if brace_problems(final):
        problems.append("placeholders: broken brace in final")
    en_plain, fin_plain = PH_RE.sub(" ", en), PH_RE.sub(" ", final)
    for num in NUM_RE.findall(en_plain):
        if num not in fin_plain:
            problems.append(f"numbers: '{num}' is missing")
    if any(c.isdigit() and not ("0" <= c <= "9") for c in final):
        problems.append("digits: use 0-9, not script digits")
    if any(is_emoji(c) for c in final):
        problems.append("emoji: remove emoji")
    for t in terms:
        if t["applies"] and src["category"].strip() not in t["applies"]:
            continue
        if not term_in(t["term"], en_plain):  # placeholders such as {ghat} are not terms
            continue
        if t["rule"] == "keep_latin":
            if t["term"] not in final:
                problems.append(f"keep_latin: '{t['term']}' must appear unchanged")
        elif t["options"] and not any(o in final for o in t["options"]):
            problems.append(f"glossary: '{t['term']}' should be one of: {' | '.join(t['options'])}")
    name, lo, hi = SCRIPTS[lang]
    keep = [t["term"] for t in terms if t["rule"] == "keep_latin"]
    letters_text = fin_plain
    for k in keep:
        letters_text = letters_text.replace(k, " ")
    letters = [c for c in letters_text if unicodedata.category(c)[0] in ("L", "M")]
    in_script = sum(1 for c in letters if lo <= ord(c) <= hi)
    ratio = in_script / len(letters) if letters else 0.0
    if ratio < 0.6:
        problems.append(f"script: only {ratio:.0%} of letters are {name}")
    filled = PH_RE.sub(lambda m: max(samples.get(m.group(1), ["?"]), key=len), final)
    enc, units, parts = sms_parts(filled)
    budget = BUDGET.get(src["priority"].strip(), 2)
    if parts > budget:
        problems.append(f"length: {parts} SMS parts ({units} {enc} units), budget is {budget}")
    edit = levenshtein(raw, final) / max(len(raw), len(final), 1) if raw else 1.0
    if raw and raw == final:
        warnings.append("final is identical to mt_raw (was it really reviewed?)")
    elif edit > 0.6:
        warnings.append(f"very large edit ({edit:.0%}); consider improving the prompt instead")
    return problems, warnings, {"encoding": enc, "units": units, "parts": parts, "budget": budget, "edit": edit}


# -------------------------------------------------------------------- main
def main():
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description="QA checker for localised SMS templates")
    ap.add_argument("--lang", required=True, choices=sorted(SCRIPTS))
    ap.add_argument("--source", required=True)
    ap.add_argument("--glossary", required=True)
    ap.add_argument("--translations", required=True)
    ap.add_argument("--samples", default=str(ROOT / "source" / "placeholder_samples.json"))
    ap.add_argument("--out", default="qa_report.md")
    a = ap.parse_args()

    samples = json.loads(Path(a.samples).read_text(encoding="utf-8"))
    src_rows = read_csv(a.source, ["template_id", "category", "priority", "text_en"])
    gl_rows = read_csv(a.glossary, ["term_en", "rule", "target"])
    tr_rows = read_csv(a.translations, ["template_id", "mt_raw", "final"])

    source_problems = lint_source(src_rows, samples)
    terms, glossary_problems = load_glossary(gl_rows)
    src = {}
    for r in src_rows:
        src.setdefault(r["template_id"].strip(), r)
    trans = {}
    coverage = []
    for r in tr_rows:
        tid = r["template_id"].strip()
        if tid in trans:
            coverage.append(f"{tid}: more than one translation row")
        elif tid not in src:
            coverage.append(f"{tid}: not in the source file")
        trans.setdefault(tid, r)
    for tid in src:
        if tid not in trans:
            coverage.append(f"{tid}: no translation row")

    results, fail_counter = [], Counter()
    for tid, s in src.items():
        if tid not in trans:
            results.append((tid, s, ["coverage: no translation row"], [], {}))
            fail_counter["coverage"] += 1
            continue
        probs, warns, info = check_row(s, trans[tid], terms, samples, a.lang)
        for p in probs:
            fail_counter[p.split(":")[0]] += 1
        results.append((tid, s, probs, warns, info))

    passed = sum(1 for r in results if not r[2])
    hard = len(source_problems) + len(glossary_problems) + len(coverage) + sum(len(r[2]) for r in results)
    edits = [r[4]["edit"] for r in results if r[4]]
    untouched = sum(1 for r in results if any("identical" in w for w in r[3]))
    lines = [
        "# SMS localisation QA report", "",
        f"- Checker version: {VERSION}",
        f"- Run at: {dt.datetime.now().isoformat(timespec='seconds')}",
        f"- Language: {a.lang} ({SCRIPTS[a.lang][0]})",
        f"- Source: `{a.source}` ({len(src)} templates)",
        f"- Glossary: `{a.glossary}` ({len(terms)} terms)",
        f"- Translations: `{a.translations}` ({len(tr_rows)} rows)", "",
        "## Summary", "",
        "| Measure | Value |", "| --- | --- |",
        f"| Templates that pass every check | {passed} of {len(src)} |",
        f"| Hard problems in total | {hard} |",
        f"| Source file problems | {len(source_problems)} |",
        f"| Glossary problems | {len(glossary_problems)} |",
        f"| Coverage problems | {len(coverage)} |",
        f"| Mean edit rate, mt_raw to final | {(sum(edits) / len(edits)) if edits else 0:.1%} |",
        f"| Rows where final = mt_raw | {untouched} |",
        f"| RESULT | {'PASS' if hard == 0 else 'FAIL'} |", "",
    ]
    for title, items in (("Source file problems", source_problems), ("Glossary problems", glossary_problems),
                         ("Coverage problems", coverage)):
        if items:
            lines += [f"## {title}", ""] + [f"- {x}" for x in items] + [""]
    if fail_counter:
        lines += ["## Failures by check", "", "| Check | Count |", "| --- | --- |"]
        lines += [f"| {k} | {v} |" for k, v in fail_counter.most_common()] + [""]
    lines += ["## Per template", "",
              "| Template | Priority | Encoding | Units | Parts / budget | Edit rate | Status | Problems and warnings |",
              "| --- | --- | --- | --- | --- | --- | --- | --- |"]
    for tid, s, probs, warns, info in results:
        notes = "; ".join(probs + [f"warning: {w}" for w in warns]).replace("|", "/")
        lines.append(f"| {tid} | {s['priority']} | {info.get('encoding', '')} | {info.get('units', '')} | "
                     f"{str(info.get('parts', '')) + ' / ' + str(info.get('budget', '')) if info else ''} | "
                     f"{(format(info['edit'], '.0%')) if info else ''} | {'pass' if not probs else 'FAIL'} | {notes} |")
    Path(a.out).write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{passed} of {len(src)} templates pass. Hard problems: {hard}. Report written to {a.out}")
    for x in source_problems + glossary_problems + coverage:
        print("  -", x)
    sys.exit(0 if hard == 0 else 1)


if __name__ == "__main__":
    main()
