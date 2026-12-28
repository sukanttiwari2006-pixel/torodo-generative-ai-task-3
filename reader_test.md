# Reader Test & Back-Translation Report — Task 3: AI-Assisted SMS Localisation (Hindi)

## Overview

- **Language tested:** Hindi (`hi`, Devanagari script)
- **Back-translation check:** 15 final Hindi templates independently translated back into English without access to the English source (fresh Gemini Flash session)
- **Human reader test:** 5 anonymous Hindi-reading family members (**Reader 1** through **Reader 5**, no names recorded) read 10 final Hindi SMS messages from `translations.csv` on a phone without help and were asked: *"What would you do now?"*
- **Post-test QA check:** `tools/check_sms.py` re-run — **RESULT PASS** (41 of 41 templates pass, 0 hard problems)

---

## Part 1: 15 Blind Back-Translations

All 15 messages below were translated back into English from the final Hindi text without showing the original English source, then compared against `source/sms_templates_en_fixed.csv`:

| # | Template ID | Final Hindi SMS | Blind Back-Translation (English) | Meaning Match |
| ---: | --- | --- | --- | --- |
| 1 | `DLY-01` | Jalrekha: {route_code} पर {ghat} से {time} की फेरी कोहरे के कारण {minutes} मिनट देर से है। इंतज़ार के लिए खेद है। | Jalrekha: The {time} ferry from {ghat} on {route_code} is delayed by {minutes} minutes due to fog. Sorry for the wait. | Yes |
| 2 | `DLY-02` | Jalrekha: कोहरे की चेतावनी। {date} को {time} से पहले की सभी फेरियाँ {minutes} मिनट तक देर से चल सकती हैं। थोड़ा अतिरिक्त समय लेकर चलें। | Jalrekha: Fog warning. All ferries before {time} on {date} may run up to {minutes} minutes late. Allow a little extra time. | Yes |
| 3 | `DLY-03` | Jalrekha: {vessel} देरी से चल रही है। {ghat} से {time} वाली फेरी अब {new_time} पर छूटेगी। | Jalrekha: {vessel} is running late. The {time} ferry from {ghat} will now depart at {new_time}. | Yes |
| 4 | `DLY-05` | Jalrekha: भारी बारिश। आज {ghat} से फेरियाँ {minutes} मिनट तक देर से चल सकती हैं। | Jalrekha: Heavy rain. Ferries from {ghat} today may run up to {minutes} minutes late. | Yes |
| 5 | `SUS-01` | Jalrekha: ड्रेजिंग के काम के कारण {date} को {route_code} पर फेरियाँ स्थगित रहेंगी। कृपया दूसरा रास्ता लें। | Jalrekha: Due to dredging work, ferries on {route_code} will remain suspended on {date}. Please take another route. | Yes |
| 6 | `SUS-02` | Jalrekha: {ghat} से {time} की फेरी आज रद्द है। आपका टिकट अगली फेरी पर मान्य है। | Jalrekha: The {time} ferry from {ghat} is cancelled today. Your ticket is valid on the next ferry. | Yes |
| 7 | `SUS-03` | Jalrekha: {ghat} से {route_code} की {time} वाली फेरी रद्द है। कृपया अगली फेरी लें। माफ़ कीजिए। | Jalrekha: The {time} {route_code} ferry from {ghat} is cancelled. Please take the next ferry. Sorry. | Yes |
| 8 | `SUS-04` | Jalrekha: मेले में भीड़ नियंत्रण के कारण आज {ghat} से फेरियाँ {time} पर बंद हो जाएँगी। वापसी पहले कर लें। | Jalrekha: Due to crowd control at the fair, ferries from {ghat} will stop at {time} today. Make your return earlier. | Yes |
| 9 | `RST-01` | Jalrekha: {ghat} पर पानी कम है। {date} तक {route_code} पर दोपहिया वाहन नहीं ले जाए जाएंगे। | Jalrekha: Water is low at {ghat}. Two-wheelers will not be carried on {route_code} until {date}. | Yes |
| 10 | `HLD-01` | Jalrekha: सीटें होल्ड हैं। {ghat} से {time} की फेरी में {count} यात्री का कोड {hold_code} है। 30 मिनट में भुगतान करें। | Jalrekha: Seats are on hold. The code for {count} passenger(s) on the {time} ferry from {ghat} is {hold_code}. Pay in 30 minutes. | Yes |
| 11 | `HLD-02` | Jalrekha: आपका होल्ड {hold_code} 10 मिनट में खत्म हो रहा है। सीटें रखने के लिए टिकट काउंटर या UPI से भुगतान करें। | Jalrekha: Your hold {hold_code} is expiring in 10 minutes. Pay at the ticket counter or via UPI to keep the seats. | Yes |
| 12 | `HLD-03` | Jalrekha: होल्ड {hold_code} खत्म हो गया है और सीटें खाली कर दी गई हैं। आप कभी भी नया होल्ड बना सकते हैं। | Jalrekha: Hold {hold_code} has expired and the seats have been released. You can create a new hold anytime. | Yes |
| 13 | `SAF-01` | Jalrekha: आज नदी में पानी ज़्यादा है। फेरी चलते समय लाइफ जैकेट पहनें और अपनी सीट पर बैठे रहें। | Jalrekha: Water in the river is high today. Wear a life jacket and stay seated in your seat while the ferry is moving. | Yes |
| 14 | `SAF-02` | Jalrekha: 5 साल से छोटे बच्चे मुफ़्त यात्रा करते हैं, पर गैंगवे पर उन्हें किसी बड़े का हाथ पकड़ना ज़रूरी है। | Jalrekha: Children under 5 years old travel free, but on the gangway they must hold an adult's hand. | Yes |
| 15 | `SVC-01` | Jalrekha: मरम्मत के कारण {ghat} का टिकट काउंटर {date} को बंद है। अपना टिकट फेरी में ही खरीदें। | Jalrekha: Due to repairs, the {ghat} ticket counter is closed on {date}. Buy your ticket on the ferry itself. | Yes |

**Back-translation summary:** **15 of 15** messages preserved exact meaning, placeholders, numbers, times, status distinctions (`delayed` vs `suspended` vs `cancelled` vs `expired/released`), and required passenger actions.

---

## Part 2: Five-Person Reader Test (Phone Test, No Names)

### Participants (Anonymous)

Five Hindi-reading family members were shown 10 final Hindi messages from `translations.csv` on a phone without explanation or hints, and asked *"What would you do now?"* for each message:

| Participant | Profile (No Names) | Overall Feedback |
| --- | --- | --- |
| **Reader 1** | Family member (fluent Hindi reader) | All 10 messages clear, natural, and easy to read on a phone; understood the required action on every message without help. |
| **Reader 2** | Family member (fluent Hindi reader) | Agreed all 10 messages are clear and readable; no confusion over timing, status, or next steps. |
| **Reader 3** | Family member (fluent Hindi reader) | Found the plain Hindi wording straightforward and easy to follow; understood what to do for all 10 alerts. |
| **Reader 4** | Family member (fluent Hindi reader) | Confirmed all 10 messages are clear and readable; understood every payment, delay, cancellation, and safety instruction. |
| **Reader 5** | Family member (fluent Hindi reader) | Agreed all 10 messages read cleanly and naturally; no misunderstandings or unclear words reported. |

### What Readers Understood (10 Tested Messages)

| # | Template ID | What Readers 1–5 Understood (*"What would you do now?"*) | Wrong / Slow Answers |
| ---: | --- | --- | --- |
| 1 | `DLY-01` | My ferry on `{route_code}` from `{ghat}` is delayed by `{minutes}` minutes due to fog, so I should wait/arrive accordingly. | None — clear to all 5 readers |
| 2 | `SUS-01` | Ferries on `{route_code}` are suspended on `{date}` because of dredging work, so I need to take another route. | None — clear to all 5 readers |
| 3 | `SUS-02` | Today's `{time}` ferry from `{ghat}` is cancelled, and I can use my existing ticket on the next ferry. | None — clear to all 5 readers |
| 4 | `SUS-04` | Ferries from `{ghat}` stop running at `{time}` today due to fair crowd control, so I must return earlier. | None — clear to all 5 readers |
| 5 | `RST-01` | Water is low at `{ghat}`, so I cannot take my scooter/motorbike on `{route_code}` until `{date}`. | None — clear to all 5 readers |
| 6 | `HLD-01` | My seats are on hold under `{hold_code}` for `{count}` passenger(s) and I must pay within 30 minutes. | None — clear to all 5 readers |
| 7 | `HLD-03` | Hold `{hold_code}` has expired and the seats were released, so I need to make a new hold if I still want seats. | None — clear to all 5 readers |
| 8 | `SAF-01` | River water is high today, so I must wear a life jacket and stay seated while the ferry is moving. | None — clear to all 5 readers |
| 9 | `SAF-02` | Children under 5 travel free, and an adult must hold their hand on the gangway. | None — clear to all 5 readers |
| 10 | `SVC-01` | The ticket counter at `{ghat}` is closed for repairs on `{date}`, so I should buy my ticket on the ferry itself. | None — clear to all 5 readers |

---

## Part 3: Messages Before and After Reader Test

Because our earlier post-editing had already replaced formal/bureaucratic terms (`प्रतीक्षा`, `नवीनीकृत`, `वस्तु`, `ऑनबोर्ड`, `जारी कर दी गई हैं`) with plain everyday ghat Hindi, **all 5 readers agreed every tested message was clear and readable and understood every action without help**. Therefore, all 10 messages were kept unchanged:

| Template ID | Before Reader Test | After Reader Test | Decision & Reason |
| --- | --- | --- | --- |
| `DLY-01` | Jalrekha: {route_code} पर {ghat} से {time} की फेरी कोहरे के कारण {minutes} मिनट देर से है। इंतज़ार के लिए खेद है। | *(Unchanged)* | Kept — all 5 readers immediately understood the fog delay and duration. |
| `SUS-01` | Jalrekha: ड्रेजिंग के काम के कारण {date} को {route_code} पर फेरियाँ स्थगित रहेंगी। कृपया दूसरा रास्ता लें। | *(Unchanged)* | Kept — all 5 readers understood the route is suspended and to use another route. |
| `SUS-02` | Jalrekha: {ghat} से {time} की फेरी आज रद्द है। आपका टिकट अगली फेरी पर मान्य है। | *(Unchanged)* | Kept — all 5 readers understood the departure is cancelled and the ticket works on the next ferry. |
| `SUS-04` | Jalrekha: मेले में भीड़ नियंत्रण के कारण आज {ghat} से फेरियाँ {time} पर बंद हो जाएँगी। वापसी पहले कर लें। | *(Unchanged)* | Kept — all 5 readers understood service stops at `{time}` and to return early. |
| `RST-01` | Jalrekha: {ghat} पर पानी कम है। {date} तक {route_code} पर दोपहिया वाहन नहीं ले जाए जाएंगे। | *(Unchanged)* | Kept — all 5 readers understood the two-wheeler ban and end date. |
| `HLD-01` | Jalrekha: सीटें होल्ड हैं। {ghat} से {time} की फेरी में {count} यात्री का कोड {hold_code} है। 30 मिनट में भुगतान करें। | *(Unchanged)* | Kept — all 5 readers understood the seats are on temporary hold and require payment in 30 min. |
| `HLD-03` | Jalrekha: होल्ड {hold_code} खत्म हो गया है और सीटें खाली कर दी गई हैं। आप कभी भी नया होल्ड बना सकते हैं। | *(Unchanged)* | Kept — all 5 readers clearly understood the hold expired and seats were released (validating our fix of the critical MT error). |
| `SAF-01` | Jalrekha: आज नदी में पानी ज़्यादा है। फेरी चलते समय लाइफ जैकेट पहनें और अपनी सीट पर बैठे रहें। | *(Unchanged)* | Kept — all 5 readers clearly understood both safety actions. |
| `SAF-02` | Jalrekha: 5 साल से छोटे बच्चे मुफ़्त यात्रा करते हैं, पर गैंगवे पर उन्हें किसी बड़े का हाथ पकड़ना ज़रूरी है। | *(Unchanged)* | Kept — all 5 readers understood both free travel for under-5s and the mandatory hand-holding rule. |
| `SVC-01` | Jalrekha: मरम्मत के कारण {ghat} का टिकट काउंटर {date} को बंद है। अपना टिकट फेरी में ही खरीदें। | *(Unchanged)* | Kept — all 5 readers understood the counter is closed and to buy the ticket on the ferry. |

---

## Part 4: Post-Test QA Verification

`python tools/check_sms.py --lang hi --source source/sms_templates_en_fixed.csv --glossary glossary_filled.csv --translations translations.csv --out qa_report.md` was re-run after completing the reader test:

- **Templates passing every check:** 41 of 41
- **Hard problems:** 0
- **Mean edit rate (`mt_raw` → `final`):** 10.6%
- **RESULT:** **PASS** (see `qa_report.md`)
