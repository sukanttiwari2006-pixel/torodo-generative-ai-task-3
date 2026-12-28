# Task 3: AI-Assisted SMS Localisation — Summary

## Project Overview

- **Target language:** Hindi (`hi`, Devanagari script)
- **First-draft AI model (`mt_raw`):** Gemini Flash Lite (4 batches of 10–11 templates via the prompt in `prompt.md`, pasted unchanged into `translations.csv`)
- **Independent back-translation model:** Gemini Flash (separate fresh session with no access to English source templates; 12 of 12 high-priority templates matched source meaning)
- **Templates localised:** 41 (40 original unique IDs + 1 renamed from the duplicate `DLY-02` row to `DLY-05`, preserving every passenger message)
- **QA checker result (`qa_report.md`):** **RESULT PASS** — 41 of 41 templates pass, 0 hard problems
- **Mean edit rate (`mt_raw` → `final`):** **10.6%** (matches `qa_report.md`)
- **Rows post-edited (`final != mt_raw`):** **29 of 41** (12 drafts were accurate, natural, and required no edits)
- **Source audit (`source_issues.csv`):** 10 issues fixed in `source/sms_templates_en.csv` and 4 issues fixed in `source/glossary.csv`

---

## Error Counts in AI First Drafts (`mt_raw`)

All counts below match `review_sheet.csv` (recording the worst error in each template's `mt_raw` draft across all 41 templates):

### By Error Category

| Category | Count |
| --- | ---: |
| `style` | 14 |
| `terminology` | 5 |
| `accuracy` | 5 |
| `fluency` | 4 |
| `length` | 1 |
| `locale` | 0 |
| `placeholder` | 0 |
| `none` | 12 |
| **Total** | **41** |

### By Severity

| Severity | Count |
| --- | ---: |
| `critical` | 1 |
| `major` | 10 |
| `minor` | 18 |
| `none` | 12 |
| **Total** | **41** |

---

## Three Worst AI Errors and Why They Matter

1. **`HLD-03` — Opposite-meaning mistranslation (`accuracy`, `critical`)**
   - **English (fixed):** `Jalrekha: Hold {hold_code} has expired and the seats are released. You can make a new hold any time.`
   - **AI draft (`mt_raw`):** `...होल्ड {hold_code} समाप्त हो गया है और सीटें जारी कर दी गई हैं।...`
   - **Why it matters:** In Hindi, `सीटें जारी कर दी गई हैं` means *"the seats have been issued"* — the exact opposite of *"the seats are released"*. A commuter reading this on a small screen while walking to the ghat could assume their seats were confirmed and arrive expecting a booking that no longer exists.
   - **Fix:** Changed to `सीटें खाली कर दी गई हैं` (*"the seats have been freed/released"*).

2. **`SUS-01` — Input metadata leaked into SMS output (`length`, `major`)**
   - **AI draft (`mt_raw`):** `SUS-01 | suspension | high | Jalrekha: ड्रेजिंग कार्य के कारण {date} को {route_code} पर फेरियाँ स्थगित रहेंगी। कृपया दूसरे मार्ग का उपयोग करें।`
   - **Why it matters:** The model echoed the batch input header (`SUS-01 | suspension | high | `) before `Jalrekha:`. That broke Fixed Rule 1 (brand first), exposed internal IDs to passengers, and pushed the filled SMS to **137 UCS-2 units (3 SMS parts)** — breaking the 2-part budget for a high-priority suspension alert.
   - **Fix:** Stripped the leaked metadata prefix and simplified formal `कार्य / मार्ग का उपयोग` to everyday Hindi (`ड्रेजिंग के काम / दूसरा रास्ता लें`), bringing it down to 100 UCS-2 units (2 parts).

3. **`SAF-02` — Weakened mandatory child-safety instruction (`accuracy`, `major`)**
   - **English (fixed):** `Jalrekha: Children under 5 travel free but must hold an adult's hand on the gangway.`
   - **AI draft (`mt_raw`):** `Jalrekha: 5 वर्ष से कम उम्र के बच्चे निःशुल्क यात्रा करते हैं, लेकिन गैंगवे पर उन्हें किसी वयस्क का हाथ पकड़कर चलना चाहिए।`
   - **Why it matters:** `चलना चाहिए` (*"should walk"*) turns a mandatory safety requirement (`must hold`) into a gentle suggestion, while bureaucratic words like `निःशुल्क` and `वयस्क` slow down reading at a busy river boarding ramp. (A closely related major error was **`FAR-04`**, where MT split the glossary term `अतिरिक्त शुल्क` into `अतिरिक्त रात्रि शुल्क`, breaking glossary consistency and failing the automated checker.)
   - **Fix:** Strengthened to `हाथ पकड़ना ज़रूरी है` (*"must hold"*) and replaced formal terms with everyday ghat Hindi (`5 साल से छोटे`, `मुफ़्त`, `बड़े`).

---

## What I Would Change in `prompt.md`

1. **Add 3–4 everyday-register Hindi few-shot examples:** Almost half of all errors (14 `style` errors) were stiff, bureaucratic Hindi words (`नवीनीकृत`, `समाप्त`, `वस्तु`, `वयस्क`, `प्रतीक्षा`, `प्रतिदिन`) instead of plain ghat speech (`रिन्यू`, `खत्म`, `सामान`, `बड़ों का`, `इंतज़ार`, `रोज़`). Showing 3 paired before/after examples in the prompt would eliminate most of these in the first draft.
2. **Add an explicit rule against splitting multi-word glossary terms and against echoing metadata:** Instruct the model never to insert words inside a multi-word glossary phrase (preventing `FAR-04`'s `अतिरिक्त रात्रि शुल्क`), and send input batches as clean JSON objects (`{"id": "...", "text_en": "..."}`) rather than pipe-separated lines (`SUS-01 | suspension | high | ...`) so metadata cannot leak into the SMS text.
3. **Add a strict safety-modality rule:** Explicitly tell the model to render English `must` as strong obligations (`ज़रूरी है` / direct imperative `कर दें`), never soft advice (`चाहिए`).

---

## One Check I Would Add to `tools/check_sms.py`

**Enforce brand-prefix placement (`final.startswith("Jalrekha:")`) and disallow exclamation marks (`!`).**

Currently, `check_sms.py` checks `keep_latin` terms using substring containment (`if t["term"] not in final:`). Because of that, `SUS-01`'s raw AI output (`"SUS-01 | suspension | high | Jalrekha: ..."`) **passed** the `keep_latin` check even though it violated Style Guide Fixed Rule 1 (*"Every SMS starts with `Jalrekha:` in Latin letters"*). It only failed because the leaked prefix happened to push the message over 134 UCS-2 units; on a shorter template, a leaked prefix would pass silently. Adding:

```python
if not final.startswith("Jalrekha:"):
    problems.append("brand_prefix: final text must start with 'Jalrekha:'")
if "!" in final:
    problems.append("style: remove exclamation marks")
```

would catch brand-prefix drift, prompt-metadata leakage, and exclamation-mark violations deterministically on every row.

---

## Back-Translation Verification

All **12 high-priority templates** (`DLY-01`, `DLY-02`, `DLY-03`, `DLY-05`, `SUS-01`, `SUS-02`, `SUS-03`, `SUS-04`, `RST-01`, `HLD-01`, `HLD-02`, `SAF-01`) were independently back-translated into English using a separate fresh Gemini Flash session without showing the English source. All **12 of 12** preserved exact passenger meaning, placeholders, numbers, times, and required actions (`meaning_match = yes` in `review_sheet.csv`).
