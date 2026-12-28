# Jalrekha SMS style guide (fictional organisation)

Version 1.2 · Passenger communications team, Jalrekha River Ferries (fictional)

## Who reads our SMS

Daily commuters, students, traders carrying goods, and older passengers. Many read SMS on basic phones with small screens. Most read the message once, often while walking to the ghat. Every SMS must answer: **what changed, where, when, and what should I do?**

## Voice

- Polite and plain. Use the respectful "you" form of your language (for example "आप" in Hindi).
- Use the words people say at the ghat. Avoid heavy formal words and avoid English words that have a common local word, unless the glossary says otherwise.
- Short sentences. No idioms, no jokes, no exclamation marks.
- "Sorry" and "thank you" lines are welcome, but cut them first if the message is too long.

## Fixed rules

1. **Brand first.** Every SMS starts with `Jalrekha:` in Latin letters, exactly like that.
2. **Placeholders.** Copy every `{placeholder}` exactly, braces included. Never translate the word inside the braces. You may move a placeholder to fit your grammar. The system fills them with English values such as `Teenmohana Ghat` or `MV Kokil`.
3. **Numbers.** Use the digits 0 to 9 only, not script digits. Keep every number and time from the English text. Times are 24-hour `HH:MM`.
4. **Money.** Write `₹` directly before the amount, for example `₹{fare}`.
5. **No emoji.** Emoji turn an English SMS into the expensive Unicode type and many basic phones cannot show them.
6. **Terminology.** Follow the glossary. If the glossary is wrong or has two answers for one term, fix it, use one answer everywhere, and record your decision.

## Length budget

The SMS gateway charges per part. Indian scripts are sent as Unicode (UCS-2):

| Message length (after placeholders are filled) | Parts |
| --- | --- |
| up to 70 characters | 1 |
| 71 to 134 characters | 2 |
| 135 to 201 characters | 3 |

The checker fills each placeholder with its **longest** sample value from `placeholder_samples.json` before counting.

| Priority | Maximum parts |
| --- | --- |
| high | 2 |
| normal | 2 |
| low | 3 |

To shorten: remove filler words first, then the "sorry" or "thank you" line. Never remove what changed, where, when, or what the passenger must do.

## When the English is wrong

The English templates were written by different people over several years. If a template is broken, unclear or contradicts itself, do not copy the problem into your language. Repair the English in a copy of the file first, record the problem and your fix, then translate the repaired version.
