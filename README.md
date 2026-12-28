# Task 3: AI-Assisted SMS Localisation

## Submission Quick Links (Hindi — `hi`)

- **Language:** Hindi (`hi`, Devanagari) · **Templates:** 41 · **QA Result:** **RESULT PASS** (0 hard problems, 10.6% mean edit rate)
- **Deliverables:**
  1. [source/sms_templates_en_fixed.csv](source/sms_templates_en_fixed.csv) — Audited & repaired English templates (41 rows)
  2. [source_issues.csv](source_issues.csv) — 14 logged source & glossary issues (10 template + 4 glossary) with fixes
  3. [glossary_filled.csv](glossary_filled.csv) — Cleaned 31-term Hindi glossary with inflected forms
  4. [prompt.md](prompt.md) — Reusable translation prompt, model details, and back-translation prompt
  5. [translations.csv](translations.csv) — Untouched AI first drafts (`mt_raw`), post-edited `final` Hindi SMS, and notes (29 rows edited)
  6. [qa_report.md](qa_report.md) — Unedited `tools/check_sms.py` output (`RESULT PASS`, 41/41 pass)
  7. [review_sheet.csv](review_sheet.csv) — Full 41-row error classification + 12 high-priority independent back-translations
  8. [SUMMARY.md](SUMMARY.md) — Error breakdown, worst AI errors, prompt improvements, and checker recommendation
  9. [reader_test.md](reader_test.md) — 15 blind back-translations + 5-person anonymous phone reader test results (10 messages) & before/after log

---

> **For your certificate you only need the steps in START-HERE.md.** This file describes the full version. It is optional.

**Level:** Applied · **Time:** about 16 hours · **Field:** Generative AI · **Hand in:** one public link (GitHub repository or Google Drive folder)

> Data notice: all data is synthetic and created for Torodo. Jalrekha River Ferries, its ghats, vessels, codes and phone numbers are fictional.

## The situation

Jalrekha River Ferries (fictional) sends SMS alerts to passengers: fog delays, suspended routes, seat holds, monthly pass reminders and lost-and-found notices. Today every alert goes out in English only. Many passengers would understand them faster in their own language.

The passenger communications team wants to use a free AI model to translate its 40 SMS templates into Indian languages. But they have seen machine translation go wrong before: a placeholder like `{time}` translated into a word, a fog **delay** turned into a **cancellation**, and messages so long that they cost three SMS parts instead of one or two.

Your job: localise every template into **one Indian language that you read and write well**, using an AI model for the first draft, a glossary for consistent words, and a checker script for the rules a computer can test. Then you review every line yourself, like a professional post-editor.

The English templates and the glossary were written by different people and contain mistakes. Finding and fixing them is part of the job.

## What you will practise

- Writing a reusable translation prompt that carries a glossary and style rules
- Using an AI model for a real production task and recording exactly how you used it
- Post-editing machine output, and measuring how much you had to change
- Building and fixing a termbase (glossary), including word forms in your language
- Checking AI output with automatic tests and with human review
- Spotting problems in source text before they reach users

## What is in the kit

| Path | What it is |
| --- | --- |
| `source/sms_templates_en.csv` | 41 rows: template_id, category, priority (high, normal or low), text_en and a note. Some rows have problems. |
| `source/glossary.csv` | 33 glossary rows: the English term, its type, the rule (keep_latin, translate or transliterate), the categories it applies to, a Hindi suggestion, a note, and an empty `target` column for your language. Some rows have problems. |
| `source/placeholder_samples.json` | Sample values for each placeholder. The checker uses the longest one when it counts SMS length. |
| `source/style_guide.md` | The passenger communications style guide: voice, fixed rules and the length budget. Read it first. |
| `tools/check_sms.py` | The QA checker. It tests placeholders, numbers, digits, glossary terms, script, emoji and SMS length, and writes a report. Standard library only. |
| `examples/` | A worked Hindi example with two extra templates (EX-01, EX-02): source, glossary and translations. Use it to see the file formats and to try the checker. |
| `templates/translations_TEMPLATE.csv` | Blank file to fill: template_id, mt_raw (the AI output, pasted unchanged), final (your edited text), notes. |
| `templates/review_sheet_TEMPLATE.csv` | Blank review sheet: error category, severity, what you changed, back-translation, meaning match. |
| `templates/source_issues_TEMPLATE.csv` | Blank log for problems you find in the English templates and the glossary. |
| `_build/generate.py` | The script that made the kit files. You do not need to run it. |

## What you need

- Python 3.10 or newer (to run the checker). No extra packages.
- Any **free** AI model: ChatGPT, Gemini, Claude or Microsoft Copilot in a browser, or a local model in Ollama. Use the same model for all first drafts.
- A spreadsheet that saves UTF-8 CSV: Google Sheets (File > Download > CSV) or LibreOffice Calc. Microsoft Excel's plain "CSV" option can break Indian scripts. If you use Excel, choose "CSV UTF-8".
- A free GitHub account, or Google Drive.

## Steps

1. **Pick your language and try the checker.** Choose one language from: Assamese (as), Bengali (bn), Gujarati (gu), Hindi (hi), Kannada (kn), Konkani (kok), Maithili (mai), Malayalam (ml), Marathi (mr), Odia (or), Punjabi (pa), Tamil (ta), Telugu (te) or Urdu (ur). Run the checker on the example (the command is at the top of `tools/check_sms.py`) and read the report it writes.
2. **Audit the English.** Read every template and the style guide. Copy `source/sms_templates_en.csv` to `source/sms_templates_en_fixed.csv` and repair every problem you find. Do not drop a passenger message: repair it. Record each problem in `source_issues.csv` (start from the template). The checker finds some problems; others only a careful reader will notice.
3. **Build your glossary.** Copy `source/glossary.csv` to `glossary_filled.csv`. Fix the glossary's own problems. Fill the `target` column for every translate or transliterate term. If your language changes a word's form (plural, case endings), list the forms you use, separated by `|`. Do not trust the Hindi suggestions blindly.
4. **Write your prompt.** In `prompt.md`, write the full prompt you will give the AI model: its role, the audience, the style rules, the glossary terms (only the ones a batch needs, or all of them) and the exact output format. Record the model name, where you used it (website, app or Ollama) and the date.
5. **Get the first drafts.** Send the fixed templates to the model in batches of about 10. Paste each output into the `mt_raw` column of `translations.csv` **unchanged**, even if it is wrong.
6. **Post-edit and check.** Copy `mt_raw` to `final` and edit `final` until it is correct and natural. Run the checker on your files and fix every failure. Repeat until the report says **RESULT PASS**. Write a short note for each row you changed.
7. **Review like a professional.** Fill `review_sheet.csv` for every template. Record the worst error in the **AI draft** (not your final) using these categories: accuracy, terminology, fluency, style, locale, length, placeholder or none. Severity: critical (a passenger could act wrongly, for example a wrong time, or "delayed" shown as "cancelled"), major, minor or none. Then pick the 10 high-priority templates, ask a **different** model or a fresh chat to translate your final text back into English without showing it the source, and record the back-translation and whether the meaning matches.
8. **Summarise.** Write `SUMMARY.md`: your language, the model, the error counts by category and severity, the mean edit rate from the QA report, your three worst AI errors and why they matter, what you would change in your prompt, and one check you would add to `check_sms.py`.
9. **Publish and submit.** Run the checker one last time so `qa_report.md` is current, then publish and submit.

## Deliverables

All in one public GitHub repository (or one Google Drive folder):

1. `source/sms_templates_en_fixed.csv`
2. `source_issues.csv`
3. `glossary_filled.csv`
4. `prompt.md`
5. `translations.csv`
6. `qa_report.md`, written by the checker and not edited by hand
7. `review_sheet.csv`
8. `SUMMARY.md`

## Also part of this project: Test the messages with people

Translate 15 of your final messages back into English without looking at the source, and compare the meaning. Then show 10 messages on a phone to five people who read the language, and ask each time: "What would you do now?" Write down wrong answers and slow answers, change the messages that were not understood, and run the checker again.

- **Hand in:** reader_test.md with the back translations, the five people (no names), what each one understood, and the messages before and after
- **Your reviewer checks:** Five people were asked without help, every misunderstood message was changed or the reason for keeping it is given, and the checker still shows RESULT PASS.

## How to submit

Paste your link in the Task 3 box on your Torodo dashboard. For GitHub, the repository must be public. For Google Drive, share the folder as "Anyone with the link can view". Do not change it after you submit until your review is complete. A person reviews every submission within 24 hours.

## Acceptance criteria

The reviewer will check:

1. The link opens without a login and all eight files are there.
2. `qa_report.md` says **RESULT PASS**. Its language code matches the language named in `SUMMARY.md`, and its template count equals the number of rows in your fixed source file.
3. `source_issues.csv` lists at least 6 real problems in the English templates and at least 2 in the glossary, each with a fix that you can see in the fixed files.
4. `translations.csv` has `mt_raw` filled in for every row, and `final` differs from `mt_raw` in at least 10 rows, each with a note.
5. `review_sheet.csv` has a category and severity for every template, and 10 rows with a back-translation and a meaning-match answer.
6. `prompt.md` names the model, where you used it and the date, and contains the full prompt including how you supplied the glossary.
7. The error counts in `SUMMARY.md` match `review_sheet.csv`, and the mean edit rate matches `qa_report.md`.

## Self-check before you submit

- Would a passenger reading only your SMS know what changed, where, when and what to do?
- Did you paste the AI output into `mt_raw` without "fixing" it first?
- Did any AI draft change a meaning (delay to cancellation, before to after, a number)? Did you mark it critical?
- Are you using one word for "ferry" everywhere, and did you list its other forms in your glossary?
- Does every message still fit after the longest ghat and vessel names are filled in?
- Is `qa_report.md` from your final run, not an earlier one?

## Rules

- Translate only into a language you can read and judge yourself. The point is your review, not the AI's draft.
- Do not send real phone numbers or personal data to any AI tool. The kit contains none, and your files must not either.
- You may use AI tools to help you learn, but the review sheet, source issues and summary must be your own work.
