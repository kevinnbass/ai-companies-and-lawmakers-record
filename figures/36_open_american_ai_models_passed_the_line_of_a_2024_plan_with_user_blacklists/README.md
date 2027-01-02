# The AI plan that Washington asked for had room for a blacklist of users

**In October 2022 the State Department asked for a study of the dangers of AI. The plan that came out of it, written by the contractor Gladstone AI and dated February 26, 2024, says that checks on the customers of high-risk AI "could include industry-wide blacklists and whitelists of specific users, maintained by the regulator" (page 282). Releasing a high-risk model without permission "could be grounds for criminal sanctions including jail time for the individuals responsible" (page 128). By January 1, 2027, 36 open models with an American maker, published since the plan, were above the plan's own example line for permission. The plan is the contractor's, not the State Department's view, and it never became policy.**

![The last two points of page 282 of the plan. Marked: blacklists and whitelists of specific users, maintained by the regulator; randomly interview a small subset of customers that do not raise ordinary KYC flags](CARD.png)

## What the plan says

| About | Its words | Page |
|---|---|---|
| Lists | "KYC thresholds could include industry-wide blacklists and whitelists of specific users, maintained by the regulator." | 282 |
| Interviews | "the AIMD could randomly interview a small subset of customers that do not raise ordinary KYC flags", to learn what typical use looks like | 282 |
| Police | After an AI incident, "the FAISA should be able to identify to law enforcement the end-customer who used the associated AI system" | 128, note 86 |
| Permission | "Obtain prior approval from the FAISA to sell or otherwise share the weights of any Tier 3 model" | 128 |
| Jail | "intentional or negligent release could be grounds for criminal sanctions including jail time for the individuals responsible" | 128, note 85 |
| Whose view | "The authors' views expressed in this publication do not reflect the views of the United States Department of State or the United States Government." | 1 |

KYC means "know your customer": checks on who a customer is. The AIMD is the company that makes or runs the AI. The FAISA is the new federal agency that the plan wants Congress to create. Tier 3 is the plan's example of high-risk AI.

## How many models are above the example line

![60 squares, one a model, by year. Open: 11 of 22 in 2024, 18 of 25 in 2025, 7 of 13 in 2026](CARD_2.png)

| Year | Open | All |
|---|---|---|
| 2024 | 11 | 22 |
| 2025 | 18 | 25 |
| 2026 | 7 | 13 |
| All | 36 | 60 |

2024 begins on February 27, the day after the date on the plan. Counted in Epoch AI's table of January 1, 2027: models with an American maker and an estimated training size of 10^24 operations or more. Two of the 36 are OpenAI's gpt-oss-120b and Google's Gemma 3 27B. All 60 stand in `tables/1_models_above_the_example_line.tsv`. In the table of a day earlier it was 36 of 59.

Other cuts of the same table:

| What is counted | Open | All |
|---|---|---|
| American maker, published since February 27, 2024, 10^24 operations or more | 36 | 60 |
| the same, makers of every country | 129 | 167 |
| the same, American makers, every date | 38 | 76 |

## What it means in plain words

The study was about dangerous AI. Part of the plan is about the people who use it and the people who give it away. That the plan treats users "like a suspect" is an opinion, drawn from the lists, the interviews and the police line.

The line isn't far from everyday AI. The plan names OpenAI's ChatGPT-3.5, Google's PaLM and Meta's Llama 2 as close to it (page 123).

The plan found readers. "A Narrow Path" (April 2025) names it among its sources on the risks of AI (page 4, note 7). One of that plan's four authors, Andrea Miotti, is among the many people whom Gladstone's plan thanks for "time, comments, feedback, or insights" (pages 163 and 164).

## What the other side says

- The lists and the interviews are options for high-risk AI, and the plan says what the interviews are for: understanding typical use.
- The police line is for an AI incident, so that somebody who did harm with an AI can be found.
- The authors see a model that has been given away as impossible to call back: "there are no realistic means of shutting it down or adding restrictions" (page 39).
- One of the authors told TIME that open source is "generally a wonderful phenomenon and overall massively positive for the world".

## What speaks against a big reading

- **A contractor wrote it, and it never became policy.** Page 1 says that it isn't the State Department's view.
- **"Could" is the plan's word** for the lists, the interviews and the jail.
- **The size line is an example.** The plan says that its numbers are "solely for the purpose of showing sample calculations and assumptions" (page 109).
- **Older models would as a rule have been spared:** models trained before such rules "should also be grandfathered in" (page 124). In an emergency the agency could still have moved one of them to the stricter class, with 30 days for its maker to meet the conditions. So the 36 are models above the line, not models that were banned.
- **Being thanked isn't writing or agreeing.** Dozens of people and companies are thanked.
- **The jail line was in the news in 2024.** TIME reported it on March 11, 2024.

More in `LIMITS.md`.

## Files and how to check

- `tables/`: the 60 models, the years, the other cuts, and every passage with its page and address.
- `sources/epoch_models_from_10e24.tsv`: the rows of Epoch AI's table with 10^24 operations or more. `sources/passages.tsv`: the passages. `sources/plan_page_282_last_two_points.png`: the cut-out of the page.
- `python3 build/count.py --check` counts again and stops on a change. With `epoch=FILE` and `plan=FILE` it also tests Epoch AI's whole table and a text of the plan that you saved yourself.
- `python3 build/draw.py` draws both cards (needs Pillow).

## Sources

1. Gladstone AI, "Defense in Depth: An Action Plan to Increase the Safety and Security of Advanced AI", February 26, 2024, a public copy: http://www.ibiblio.org/weidai/Gladstone%20Action%20Plan.pdf
2. Gladstone AI, page on the plan, with the request of October 2022: https://www.gladstone.ai/action-plan
3. TIME, March 11, 2024, with the contract of $250,000, "according to public records": https://time.com/6898967/ai-extinction-national-security-risks-report/
4. Epoch AI, "Data on AI models", table of January 1, 2027, Creative Commons Attribution: https://epoch.ai/data/all_ai_models.csv
5. Andrea Miotti, Tolga Bilge, Dave Kasten and James Newport, "A Narrow Path", April 2025: https://pdf.narrowpath.co/A_Narrow_Path.pdf
