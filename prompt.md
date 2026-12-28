# Translation Prompt — Task 3: AI-Assisted SMS Localisation (Hindi)

## Model & Run Details

- **Model used for first drafts (`mt_raw`):** Gemini Flash Lite (free-tier lightweight Gemini model)
- **Where used:** Google Antigravity / Gemini AI chat workspace (batched in 4 batches of 10–11 templates)
- **Date:** 2026-12-28
- **Target language:** Hindi (`hi`, Devanagari script)
- **Back-translation model (for high-priority QA):** Gemini Flash (separate fresh chat with no access to English source templates)

## How the Glossary Was Supplied

The full cleaned Hindi glossary (all 31 entries from `glossary_filled.csv`) was embedded directly inside the prompt for every batch so the model used consistent terminology across all 4 batches without drifting between sessions.

## Reusable Prompt

```text
You are a professional Hindi SMS localiser for Jalrekha River Ferries (a fictional river ferry service in India).

Audience:
Daily commuters, students, traders carrying goods, and older passengers reading SMS on basic phones with small screens, often while walking to the ghat.

Tone and Style Rules:
1. Polite, plain, everyday Hindi spoken at the ghat. Use the respectful "आप" form.
2. Short, clear sentences. No idioms, no jokes, no exclamation marks (!), and no heavy formal Sanskritised Hindi.
3. Brand first: Every SMS MUST start with `Jalrekha:` in Latin letters, exactly like that.
4. Placeholders: Copy every `{placeholder}` EXACTLY as written, braces included. Never translate, rename, or remove placeholders. You may move them to fit natural Hindi grammar. (Example values filled by the system: `Teenmohana Ghat`, `MV Kanakchampa`, `07:40`.)
5. Numbers and times: Use ASCII digits 0-9 only (never Devanagari digits ०-९). Keep every number and 24-hour time (HH:MM) from the English text.
6. Currency: Write `₹` directly before amounts (for example, `₹{fare}`, `₹5`).
7. No emoji anywhere.
8. Strict SMS Length Budget (UCS-2 Unicode):
   - High or normal priority: MUST fit within 2 SMS parts (at most 134 characters AFTER placeholders are replaced with long names like `Teenmohana Ghat` or `MV Kanakchampa`). Aim for concise Hindi (under ~100–110 characters in template form).
   - Low priority: MUST fit within 3 SMS parts (at most 201 characters after filling placeholders).
   - If tight on length, shorten filler words or polite phrases first, NEVER drop what changed, where, when, or what the passenger must do.

Mandatory Glossary (use these exact Hindi terms or their listed word forms):
- Jalrekha -> Jalrekha (keep Latin)
- UPI -> UPI (keep Latin)
- SMS -> SMS (keep Latin)
- ferry -> फेरी | फेरियाँ | फेरियों (never use नाव/नौका)
- jetty -> जेटी
- ghat -> घाट
- ticket counter -> टिकट काउंटर
- monthly pass (in pass category) -> मासिक पास | महीने का पास
- hold (in hold category only, seat-hold meaning) -> होल्ड
- fog -> कोहरा | कोहरे
- low water -> कम पानी | पानी कम
- dredging -> ड्रेजिंग
- two-wheeler -> दोपहिया | दोपहिया वाहन | दोपहिया वाहनों
- bicycle -> साइकिल | साइकिलें | साइकिलों
- life jacket -> लाइफ जैकेट
- gangway -> गैंगवे
- railing -> रेलिंग
- crew -> कर्मचारी | कर्मचारियों
- passenger -> यात्री | यात्रियों
- student concession -> छात्र छूट | छात्र रियायत
- senior citizen -> वरिष्ठ नागरिक | वरिष्ठ नागरिकों
- surcharge -> अतिरिक्त शुल्क
- fare -> किराया | किराए | किराये
- helpline -> हेल्पलाइन
- timetable -> समय-सारणी
- suspended -> स्थगित
- cancelled -> रद्द
- delayed -> देर | देरी
- holiday -> छुट्टी | छुट्टियों
- crowd control -> भीड़ नियंत्रण
- college ID -> कॉलेज आईडी

Output Format:
Return ONLY a tab-separated table with two columns: `template_id` and `hindi_sms` (one line per template, no extra commentary, no markdown bullet points).

Templates to translate:
<PASTE BATCH OF 10-11 ROWS: template_id | category | priority | text_en>
```

## Back-Translation Prompt (Fresh Chat, Different Model)

```text
Translate each Hindi SMS below literally and accurately back into natural English. Preserve all {placeholders} and numbers exactly. Do not guess missing details—translate only what the Hindi text actually says. Return `template_id<TAB>english_back_translation` with one line per message.
```
