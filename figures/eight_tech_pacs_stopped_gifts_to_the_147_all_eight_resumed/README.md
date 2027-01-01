# Eight tech PACs stopped gifts to the 147 who voted against the 2020 election result. All eight resumed

![Eight tech PACs stopped gifts to the 147 who voted against certifying the 2020 election](CARD.png)

[The picture in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

**Question:** Which tech companies went back to funding members who objected to the 2020 election?

After Jan. 6, 2021, eight tech companies on our list of AI companies said their political action committees (PACs) would not give to members of Congress who had voted against certifying the election. All eight PACs have since paid some of those members, their reports through Nov. 23, 2026, show.

The 147 are 139 House members and eight senators, all Republicans. In 2019–20 they got 17.9% of what the eight PACs gave to candidates. In 2021–22 it was 4.0%. Since 2023 it has been 19.5%: $1.35 million of $6.92 million, to 91 of the 147.

**Three named a period and kept to it.** None of them paid any of the 147 in 2021–22. Microsoft stopped "for the duration of the 2022 election cycle." Google promised no gifts "this cycle." Texas Instruments set at least that two-year cycle, The Dallas Morning News reported.

**Five named no end date in the statements below.**

| PAC | What the company said in 2021 | First gift after the vote |
|---|---|---|
| Intel | "we will not contribute" to them | March 21, 2022 |
| Oracle | suspending gifts to "anyone who voted against certifying" | Sept. 15, 2022 |
| Amazon | "suspended contributions"; would weigh members' answers | Sept. 22, 2022 |
| Meta | gifts resume, "but not to any members of Congress who voted against certifying" | June 28, 2023 |
| Cisco | no gifts "to any of the 147" | Dec. 18, 2023 |

Intel and Oracle paid other candidates before those dates, but none of the 147. Their 2021–22 shares are high because they paid many of the 147 afterwards. Intel paid the most before that cycle ended: $94,500 to 29 of them. Intel and Amazon later told reporters that they had resumed. No such notice from Meta or Cisco is on record here.

**Three other PACs show a dip, too.** At five other tech PACs with no announced stop on record here, taken together, the share went from 11.6% to 2.5% and then to 18.0%. One by one it fell at three: HPE (13.2% to 4.7%), Samsung (15.3% to 0%) and Qualcomm (3.5% to 0%), where it hangs on one gift of $5,000 in 2020. At Broadcom it rose, and SAP paid none of the 147 until 2023. SpaceX, also with no announced stop on record here, went the other way: 21.3%, 27.0%, 31.0%. All six together, SpaceX included: 15.0%, 12.2%, 25.4%. So the comparison does not settle how much of the drop came from the promises.

Dell suspended gifts to members whose "statements and activities" did not fit its principles, without naming the vote. In that cycle it paid one of the 147, Jim Banks: $5,000.

**[What this page does not show](LIMITS.md)**

## How it was counted

We matched the votes on the two objections with each PAC's payments to candidates' campaign committees, less voided and refunded gifts. The comparison group is every other PAC on our list that gave candidates $25,000 or more in both 2019–20 and 2021–22, with SpaceX shown apart. Left out are Dell, whose statement did not name the vote, and three that stopped gifts to all candidates for Congress: Salesforce, and Micron and Applied Materials, which told CNN so in 2021. Also left out is Infineon, which gave candidates $21,500 in 2021–22. We checked 23 payments in the original reports; all matched. We also looked up all 1,937 payments of HPE, Samsung, Qualcomm, SAP, Broadcom and Infineon in those PACs' 237 reports; all matched. Some lines have no committee number, or one that does not fit the printed name. We searched all payments of the 19 PACs for them and took the committee that booked the gift in its own report. Thirteen gifts to campaigns, $36,500 in all, are in the table with the right committee. One of them is SpaceX's $2,000 to "Alan Bergman for Congress": Jack Bergman's campaign [booked it](https://docquery.fec.gov/dcdev/posted/1541485.fec), and Bergman is one of the 147. Another is Cisco's $2,500 to Ted Budd, also one of the 147, filed without a number; Budd's campaign [booked it too](https://docquery.fec.gov/dcdev/posted/1872015.fec). Eight lines to joint committees and other PACs, $39,000 in all, are out; none of them had counted for the 147.

## Sources

- Votes: [House 10](https://clerk.house.gov/evs/2021/roll010.xml), [House 11](https://clerk.house.gov/evs/2021/roll011.xml), [Senate 1](https://www.senate.gov/legislative/LIS/roll_call_votes/vote1171/vote_117_1_00001.xml), [Senate 2](https://www.senate.gov/legislative/LIS/roll_call_votes/vote1171/vote_117_1_00002.xml)
- PAC reports: [Federal Election Commission](https://www.fec.gov/data/); the report behind each payment is linked in the table
- Promises: [Microsoft](https://blogs.microsoft.com/on-the-issues/2021/02/05/changes-to-political-giving/), [Google](https://www.cnbc.com/2021/01/25/google-says-pac-wont-fund-congress-members-against-election-results.html), [Texas Instruments and Dell](https://dallasnews.com/news/politics/2021/01/15/some-texas-companies-rethink-political-giving-after-capitol-riot-with-some-singling-out-electoral-college-objectors), [Intel](https://popular.info/p/these-corporations-broke-their-pledge), [Oracle and Cisco](https://popular.info/p/three-major-corporations-say-they), [Meta](https://digital-release.thehill.com/?p=555923), [Amazon](https://popular.info/p/amazon-puts-january-6-in-the-rearview)
- What companies told CNN in early 2021: [CNN survey](https://www.cnn.com/interactive/2021/01/business/corporate-pac-suspensions/)
- What Intel and Amazon said later: [Bloomberg, in Governing](https://www.governing.com/now/tech-firms-resume-financial-support-for-election-deniers)

## How to check it

From this folder, with [these packages](build/requirements.txt):

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

The first line counts every number on the picture and in the main text again from the tables and draws the picture a second time.

- [pac_payments.csv](tables/pac_payments.csv)
- [the_147.csv](tables/the_147.csv)
- [sources.tsv](sources.tsv): the papers with their addresses and hashes
