# Amazon lobbied on 56 California AI bills. The legislature's reports give its side on none

![Amazon lobbied on 56 California AI bills](CARD.png)

[The picture in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

**Question:** What side does Amazon take on California's AI bills?

Amazon's lobbying reports in California name bills but never say whether it was for or against them. The legislature's own reports often list sides, but give none for Amazon on these bills. Lobbying is counted through Sept. 30, 2026.

Amazon's lobbying reports, or those of its lobbying firms, name 56 California measures on AI since 2019. Of these, 26 became law, three became law after losing their AI part, nine were vetoed and 18 did not pass. AB 2023 and SB 1119, twin bills on companion chatbots, count as one; SB 1119 became law.

One is SB 1047, the vetoed 2024 bill on safety duties for the largest AI models. Amazon named it in all four quarters of 2024. Another is AB 1018, on automated decisions about jobs, housing and loans, which did not pass. A third, SB 947, limits the use of automated systems to discipline or fire workers. It became law on Sept. 30, 2026.

Committee and floor reports on bills commonly list supporters and opponents. We searched all 505 in the state's files for these measures. Some discuss Amazon, for example how it tracks warehouse workers. None says that Amazon supports or opposes the bill. The same kind of report names Amazon or its studios as a supporter of at least seven other bills since 2023, on computer science classes, housing, a transfer tax, the power market and alcohol advertising. In 2019 it listed Amazon as an opponent of [AB 1790](https://leginfo.legislature.ca.gov/faces/billAnalysisClient.xhtml?bill_id=201920200AB1790), on contracts between online marketplaces and their sellers. The last Senate report on that bill no longer lists it.

TechNet, a trade group, does appear. It opposed 41 of the 56 at some point and supported one if amended. TechNet's website listed Amazon as a member on Dec. 25, 2026. A member need not share its group's view.

Other AI companies are also seldom listed. Each company or group is counted on the California AI bills it lobbied on itself. Meta lobbied on 47, and the reports give its side on none; one lists it under "concerns." The count is three of 44 for Google, three of 21 for Microsoft, two of 19 for OpenAI, one of 13 for IBM, three of nine for Anthropic and none of nine for Apple. For TechNet it is 61 of 81. This is not only a pattern of tech companies: for the California Nurses Association it is 15 of 76.

Elsewhere Amazon's side is on paper. Nebraska's [list of lobbyists by bill](https://nebraskalegislature.gov/FloorDocs/Current/PDF/Lobby/activity_final_by_bill.pdf) has a column "Position". On LB 1083, a 2026 bill on frontier models and chatbots, it says "oppose" for Amazon, Google and Meta, "support" for Anthropic and "neutral" for Apple.

California looked at such a box. The [June 2021 version of SB 459](https://aelc.assembly.ca.gov/sites/aelc.assembly.ca.gov/files/202120220SB459_SB_459_%28Allen%29_.pdf) asked for "support" or "oppose" on every bill. The [version signed in 2022](https://www.fppc.ca.gov/siteassets/documents/legal_div/political_reform_act/2026/2026_Appendix_VI.pdf) (section 86116, pages 50 and 51) asks for it only on lobbying advertisements, where "no position" is also an answer, and starts one year after a new filing system is certified.

**[What this page does not show](LIMITS.md)**

## How it was counted

A bill counts when it is on our list of California AI measures and a quarterly report names it. All 56 were found again in the state's export of lobbying reports. A side is support or opposition, with or without conditions, in a committee or floor report. One bill, AB 2269 of 2020, has no such report. Letters, statements and press releases outside the reports are not counted. They add four bills for OpenAI (against SB 1047, for AB 1405, SB 813 and the twin bills AB 2023 and SB 1119) and one for Microsoft (AB 2713, support if amended). Anthropic backed SB 1047 if amended and later gave no clear side. Anthropic made the AI that helped prepare this page; the same rule applies to it.

## Sources

- [California Secretary of State: export of all lobbying reports](https://campaignfinance.cdn.sos.ca.gov/dbwebexport.zip)
- [California Legislature: bill files, with committee and floor reports](https://downloads.leginfo.legislature.ca.gov/)
- [Amazon's report for July to September 2026](https://cal-access.sos.ca.gov/PDFGen/pdfgen.prg?filingid=3226042&amendid=0)
- [TechNet: members](https://www.technet.org/our-story/members/)

## How to check it

From this folder, with [these packages](build/requirements.txt):

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

The first line counts every number on the picture and in the main text again from the tables and draws the picture a second time.

- [bills_and_sides.csv](tables/bills_and_sides.csv)
- [reports_read.csv](tables/reports_read.csv)
- [sources.tsv](sources.tsv): the papers with their addresses and hashes
