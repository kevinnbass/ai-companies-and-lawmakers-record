# All seven party leaders of 2019 to 2026 have an ex-aide who lobbied for Big Tech.

![Former aides of seven leaders of Congress, one box a person, with the companies and years. Schumer 11, McConnell 11, Pelosi 9, McCarthy 7, Thune 3, Jeffries 2, Johnson 1. Below, three old jobs as OpenAI's lobbying reports print them.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

Seven people led the two parties in the House and the Senate from January 3, 2019 to January 2, 2027. (Jim Jordan leads the House Republicans from January 3, 2027; Jordan's former aides are not counted here.) At least 44 people who had worked for one of them were later named as lobbyists for Google, Amazon, Microsoft, Meta, OpenAI, TikTok or TikTok's owner ByteDance. 22 had worked for Democrats and 22 for Republicans.

| Leader | Party | Chamber | Former aides |
| --- | --- | --- | ---: |
| Chuck Schumer | Democrat | Senate | **11** |
| Mitch McConnell | Republican | Senate | **11** |
| Nancy Pelosi | Democrat | House | **9** |
| Kevin McCarthy | Republican | House | **7** |
| John Thune | Republican | Senate | **3** |
| Hakeem Jeffries | Democrat | House | **2** |
| Mike Johnson | Republican | House | **1** |
| **Together** | | | **44** |

[Every aide with the old job as the form prints it, company, years and addresses](tables/the_44_aides.tsv) · [every report behind the count](tables/every_report.tsv)

By company, each person once: Amazon 13, Microsoft 12, Meta 11, Google 10, TikTok or ByteDance 6, OpenAI 3. Some people lobbied for two or three of them.

## What speaks against it

1. **Schumer isn't special.** McConnell has as many. On this count nobody can say that one party does it more.
2. **It's legal and common.** By [an earlier count](https://github.com/kevinnbass/anthropic-political-money-and-network/tree/main/figures/54_of_100_senators_have_an_ex_aide_lobbying_for_ai_or_tech), 54 of 100 senators had a former aide on the reports of 20 AI and tech companies in the summer of 2026, and 43 had one on the reports of 20 drugmakers.
3. **A name on a report isn't a meeting.** The reports name the House and the Senate, not the members. They don't say that anybody talked to a former boss, or that anything changed.
4. **Long careers make long lists.** Schumer and McConnell have been in the Senate for decades. Johnson came to the House in 2017. Many of the 44 worked for other members, too, and some left the leader's office long before the lobbying.
5. **Most were named by a lobbying firm,** which has many clients. 9 of the 44 stand on a company's own reports.
6. **At OpenAI two of the three stand on one report each:** McConnell's former chief of staff in early 2025, more than 20 years after that job, and Thune's former legislative director at the end of 2025, beside data centers and small business.
7. **Johnson's one former aide** had worked for him before he was Speaker and lobbied for ByteDance.

## OpenAI and three majority leaders in a row

All of it is in reports of one law firm, Akin Gump, for one client, OpenAI OpCo, LLC.

| Majority leader | The old job as printed | Report | Subject beside the name |
| --- | --- | --- | --- |
| Mitch McConnell, 2015 to January 2021 | "CoS, Sen. McConnell, 2000-02" | [January to March 2025](https://lda.gov/filings/public/filing/3b53980f-bada-4f50-8f05-47630767aaff/print/) | "Legislation and regulation related to Artificial Intelligence." |
| Chuck Schumer, January 2021 to January 2025 | "Chf Cnsl, Sen. Schumer (20-22)" | [Registration, December 22, 2023](https://lda.gov/filings/public/filing/08ac6b59-7311-48c9-9663-396fac14423e/print/) | "Legislation and regulation related to artificial intelligence." |
| John Thune, since January 2025 | "Sen. Thune, Leg. Dir (07-12)" | [October to December 2025](https://lda.gov/filings/public/filing/68344856-c86f-4b76-89a3-4990bfaea288/print/) | "Issues related to data centers and small business competitiveness." |

Schumer's former chief counsel was still named in [the report for July to September 2026](https://lda.gov/filings/public/filing/5134c182-7a89-41db-805e-afe6f927adbd/print/), posted October 20, 2026. The same report names a second former aide of Thune: "Leg. Aide, Sen. Thune (2025 - 2026)". [All seven entries](tables/openai_and_three_majority_leaders.tsv).

The registration came at the end of the year in which Schumer and three other senators held ["nine bipartisan AI Insight Forums in the fall of 2023"](https://www.schumer.senate.gov/imo/media/doc/Roadmap_Electronic1.32pm.pdf).

## How it was counted

- **The leaders:** the top leader of each party in each chamber since the Congress of 2019 began on January 3, 2019. [Senate list](https://www.senate.gov/about/parties-leadership/majority-minority-leaders.htm). [List of both chambers](https://github.com/unitedstates/congress-legislators). In the House: Pelosi and Jeffries for the Democrats, McCarthy and Johnson for the Republicans.
- **The companies:** the six for which a former Schumer aide had been found. ByteDance counts with TikTok.
- **A former aide:** a lobbying form gives a job for the leader by name, in the leader's office or on a committee under that leader. Internships don't count.
- **The link:** the job and the company stand under the same lobbyist number. A match by name alone doesn't count.
- **The years:** reports for 1999 to 2025 were searched. The first that counts is from 2007.
- **[Left out, with the reason](tables/left_out_of_the_count.tsv).** Each of the three biggest lists would have one more by name alone.

## How to check it

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

It needs Python 3.11 or later and [Pillow](build/requirements.txt). It counts the tables again and draws the card again. Success ends with `count: PASS`. [Addresses, days and file hashes](sources.tsv).
