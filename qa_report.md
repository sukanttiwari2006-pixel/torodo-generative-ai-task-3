# SMS localisation QA report

- Checker version: 1.0
- Run at: 2026-12-28T22:12:56
- Language: hi (Devanagari)
- Source: `source/sms_templates_en_fixed.csv` (41 templates)
- Glossary: `glossary_filled.csv` (31 terms)
- Translations: `translations.csv` (41 rows)

## Summary

| Measure | Value |
| --- | --- |
| Templates that pass every check | 41 of 41 |
| Hard problems in total | 0 |
| Source file problems | 0 |
| Glossary problems | 0 |
| Coverage problems | 0 |
| Mean edit rate, mt_raw to final | 10.6% |
| Rows where final = mt_raw | 12 |
| RESULT | PASS |

## Per template

| Template | Priority | Encoding | Units | Parts / budget | Edit rate | Status | Problems and warnings |
| --- | --- | --- | --- | --- | --- | --- | --- |
| DLY-01 | high | UCS-2 | 104 | 2 / 2 | 7% | pass |  |
| DLY-02 | high | UCS-2 | 131 | 2 / 2 | 11% | pass |  |
| DLY-03 | high | UCS-2 | 98 | 2 / 2 | 9% | pass |  |
| DLY-04 | normal | UCS-2 | 83 | 2 / 2 | 25% | pass |  |
| DLY-05 | high | UCS-2 | 82 | 2 / 2 | 0% | pass | warning: final is identical to mt_raw (was it really reviewed?) |
| SUS-01 | high | UCS-2 | 100 | 2 / 2 | 34% | pass |  |
| SUS-02 | high | UCS-2 | 87 | 2 / 2 | 0% | pass | warning: final is identical to mt_raw (was it really reviewed?) |
| SUS-03 | high | UCS-2 | 92 | 2 / 2 | 10% | pass |  |
| SUS-04 | high | UCS-2 | 113 | 2 / 2 | 24% | pass |  |
| SUS-05 | normal | UCS-2 | 85 | 2 / 2 | 0% | pass | warning: final is identical to mt_raw (was it really reviewed?) |
| RST-01 | high | UCS-2 | 93 | 2 / 2 | 0% | pass | warning: final is identical to mt_raw (was it really reviewed?) |
| RST-02 | normal | UCS-2 | 101 | 2 / 2 | 30% | pass |  |
| RST-03 | normal | UCS-2 | 72 | 2 / 2 | 0% | pass | warning: final is identical to mt_raw (was it really reviewed?) |
| HLD-01 | high | UCS-2 | 115 | 2 / 2 | 23% | pass |  |
| HLD-02 | high | UCS-2 | 108 | 2 / 2 | 4% | pass |  |
| HLD-03 | normal | UCS-2 | 99 | 2 / 2 | 12% | pass |  |
| HLD-04 | normal | UCS-2 | 80 | 2 / 2 | 0% | pass | warning: final is identical to mt_raw (was it really reviewed?) |
| HLD-05 | normal | UCS-2 | 105 | 2 / 2 | 17% | pass |  |
| PAS-01 | normal | UCS-2 | 111 | 2 / 2 | 14% | pass |  |
| PAS-02 | normal | UCS-2 | 88 | 2 / 2 | 26% | pass |  |
| PAS-03 | normal | UCS-2 | 112 | 2 / 2 | 6% | pass |  |
| PAS-04 | low | UCS-2 | 93 | 2 / 3 | 0% | pass | warning: final is identical to mt_raw (was it really reviewed?) |
| FAR-01 | normal | UCS-2 | 99 | 2 / 2 | 6% | pass |  |
| FAR-02 | normal | UCS-2 | 88 | 2 / 2 | 7% | pass |  |
| FAR-03 | normal | UCS-2 | 91 | 2 / 2 | 8% | pass |  |
| FAR-04 | low | UCS-2 | 86 | 2 / 3 | 12% | pass |  |
| LST-01 | normal | UCS-2 | 130 | 2 / 2 | 7% | pass |  |
| LST-02 | low | UCS-2 | 99 | 2 / 3 | 10% | pass |  |
| LST-03 | low | UCS-2 | 91 | 2 / 3 | 4% | pass |  |
| TMT-01 | normal | UCS-2 | 98 | 2 / 2 | 0% | pass | warning: final is identical to mt_raw (was it really reviewed?) |
| TMT-02 | normal | UCS-2 | 76 | 2 / 2 | 12% | pass |  |
| TMT-03 | normal | UCS-2 | 72 | 2 / 2 | 0% | pass | warning: final is identical to mt_raw (was it really reviewed?) |
| TMT-04 | low | UCS-2 | 80 | 2 / 3 | 0% | pass | warning: final is identical to mt_raw (was it really reviewed?) |
| SAF-01 | high | UCS-2 | 94 | 2 / 2 | 20% | pass |  |
| SAF-02 | normal | UCS-2 | 108 | 2 / 2 | 34% | pass |  |
| SAF-03 | low | UCS-2 | 87 | 2 / 3 | 0% | pass | warning: final is identical to mt_raw (was it really reviewed?) |
| SAF-04 | normal | UCS-2 | 90 | 2 / 2 | 16% | pass |  |
| SVC-01 | normal | UCS-2 | 107 | 2 / 2 | 12% | pass |  |
| SVC-02 | normal | UCS-2 | 91 | 2 / 2 | 0% | pass | warning: final is identical to mt_raw (was it really reviewed?) |
| SVC-03 | low | UCS-2 | 110 | 2 / 3 | 25% | pass |  |
| SVC-04 | low | UCS-2 | 75 | 2 / 3 | 9% | pass |  |
