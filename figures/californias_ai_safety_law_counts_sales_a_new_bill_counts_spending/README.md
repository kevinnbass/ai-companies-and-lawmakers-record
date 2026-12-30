# California's AI safety law spares the newcomer. A new bill doesn't

California, New York, Connecticut and Illinois each have a safety law for the most powerful AI models. In all four, the heaviest duties start above $500 million a year in sales. A company with less in sales is spared them, however much it spends.

AB 1, filed in California on December 7, 2026, would rewrite that state's law. It drops the sales line. Its heaviest duties start above $100 million of spending on frontier AI in 12 months.

Anthropic in 2024 had $386 million in sales and spent $2,522 million on computing. That is under the law's sales line and over the bill's spending line.

![Anthropic's sales and computing costs, 2023 to 2025, against the law's line of $500 million in sales and the bill's line of $100 million in spending](CARD.png)

| Anthropic | Sales | Computing | The law's sales line, $500 million | The bill's spending line, $100 million |
|---|---:|---:|---|---|
| 2023 | $41 million | $433 million | under | over |
| 2024 | $386 million | $2,522 million ($2.5 billion) | under | over |
| 2025 | $4,585 million ($4.6 billion) | $7,326 million ($7.3 billion) | over | over |

Neither text was in force in those years.

## The two texts

| | The law, SB 53 | The bill, AB 1 |
|---|---|---|
| Models that count | trained with more than 10^26 operations | above 10^25, or with a dangerous capability at any size |
| Heaviest duties start above | $500 million in sales in the last calendar year | $100 million of frontier spending in the last 12 months |
| What they are | publish a safety plan and keep to it, report on risks | the same, plus notice 30 days before the first training run, and a state-assigned "embedded evaluator" inside, paid by the company "at a reasonable market rate" |
| Duties below that line | a public report on each new model and notice of serious incidents | the list below, from $10 million of frontier spending |
| Left alone | who trains no such model | also who spends under $10 million |

**The inspector starts above $100 million. Other new duties start at $10 million.** Section 22757.12.3 of AB 1 binds every "frontier developer" from there up:
- Assess each model, and bring the likelihood of a catastrophic risk down to "negligible" before use or release.
- Keep "active and continuous human oversight", and keep a record of the model's actions for at least five years.
- Be able to suspend everything. Stop use and release when the risk isn't negligible.
- The penalty goes up to $1 million or a percentage of global revenue that the bill leaves blank, whichever is greater, per violation per day (section 22757.15).

One duty gets lighter: only those above $100 million would still have to publish a report on each new model.

## 43 bills and laws

| When do the heaviest duties start? | Bills and laws |
|---|---:|
| Sales only | 17 |
| Sales and spending, both | 1 |
| Sales or spending, either one | 5 |
| Spending only | 15 |
| No size line | 5 |

The four laws are in the first group. Of the 14 filed since September 2026, three are. Eight of those 14 draw the computing line at 10^25. None of the 29 before did. Every bill with its words: `tables/bills.tsv`.

## Who asked for what, in writing

| Who | When | What |
|---|---|---|
| Engine, a group that speaks for startups | August 6, 2024 | Against SB 1047. It warned that lawmakers might decide "the threshold should be revised downward to expand the number of entities regulated" |
| The opponents of SB 1047 ($100 million to train one model, vetoed) | October 7, 2024 | 159 names in the Senate's analysis, Y Combinator among them |
| Anthropic | July 2025 | Exempt smaller developers. Its examples: $100 million in sales, or $1 billion a year on research or capital spending |
| The opponents of SB 53 ($500 million in sales, signed) | September 9, 2025 | 8 names |
| Supporters of SB 53 | September 2025 | "It would impose no burden on smaller companies" |
| Anthropic | June 2026 | Models above 10^25, from companies with more than $500 million a year in AI sales or more than $1 billion a year on AI research and development |
| Anthropic's CEO | December 8, 2026 | On the new bills: "too early for us to take a position", and "most startups will continue to be exempt". He called the law's line of 10^26 "an important loophole where, e.g., Opus 5.5 would not have been subject to regulation" |

SB 1047 also had other duties. The two lists don't show that the sales line alone calmed the opponents.

## What does it cost?

We found no government estimate of what AB 1 or SB 53 would cost a company. The nearest is a federal survey plan of September 2024 for models above 10^26: 5,000 hours a year for all companies together, and "between zero and 15" of them. That was for a survey, not for plans, audits or evaluators.

## Sources
- California, SB 53: https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260SB53
- California, AB 1 (ASSURE Act): https://assureact.org/text
- California, SB 27: https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202720280SB27
- New York, S 8828: https://legislation.nysenate.gov/pdf/bills/2025/S8828
- Connecticut, Public Act 26-15: https://www.cga.ct.gov/2026/ACT/PA/PDF/2026PA-00015-R00SB-00005-PA.PDF
- Illinois, SB 315: https://www.ilga.gov/legislation/104/SB/10400SB0315enr.htm
- Anthropic, prospectus, November 18, 2026: https://www.sec.gov/Archives/edgar/data/2130357/000162828026074944/anthropicpbc-424b4.htm
- Anthropic, "The need for transparency in Frontier AI", July 7, 2025: https://www.anthropic.com/news/the-need-for-transparency-in-frontier-ai
- Anthropic, policy framework, June 2026: https://www-cdn.anthropic.com/files/4zrzovbb/website/0a58d567024a8b448ff15158ebc3625328dfcc1f.pdf
- Anthropic's CEO on the new bills, December 8, 2026: https://x.com/DarioAmodei/status/2130409054237298715
- Epoch AI, all models: https://epoch.ai/data/all_ai_models.csv
- Every file with its address, day and sha256: `sources.tsv`

## How to check
```
python3 build/build.py --check
sha256sum -c MANIFEST.sha256
```

It makes the table again, looks for every quotation in the bill's text, sorts the bills a second time from their own words, and recounts the two lists and the prospectus. It needs Python 3. `python3 build/build.py` draws the card (needs Pillow and brotli).

To see it yourself, open AB 1 and look for "Large frontier developer" in section 22757.11(n). Then look for the same words in SB 53, section 22757.11(j).

## What speaks against a big reading
- **A company with $2.5 billion for computing is no ordinary startup.** Most startups never spend $100 million on frontier AI, and AB 1 leaves out everyone under $10 million. Anthropic's CEO is right that most stay exempt. What holds is narrower: AB 1 counts the money spent before the money earned.
- **It is one bill.** SB 27, filed in California the same day, keeps the $500 million sales line. Its extra duties start above $1 billion of spending.
- **The law can miss giants too.** Its computing line of 10^26 would have missed Opus 5.5, by the CEO's own post. That is the computing line, not the size line.
- **Computing isn't all research.** Part of the $2,522 million served customers, and the split isn't printed in the passages saved here. 4% of it is enough to cross $100 million.
- **The dollars alone don't decide.** AB 1 also needs a model above 10^25 or with a dangerous capability. For Anthropic in 2024 that rests on one estimate, 2.7 times 10^25, which Epoch AI marks speculative.
- **Anthropic didn't ask for AB 1's line.** Its own plan of June 2026 puts the spending line at $1 billion, ten times higher.

More: [LIMITS.md](LIMITS.md).
