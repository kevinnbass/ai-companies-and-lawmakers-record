# 179 of 317 AI and tech lobbyists who once worked for a member of the 2025-2026 Congress gave that member money

![179 of 317 AI and tech lobbyists who once worked for a member of the 2025-2026 Congress gave that member money](CARD.png)

[The picture in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

**Question:** Do lobbyists give money to the members of Congress they used to work for?

More than half did, out of their own pockets, at least once since January 2021. The gift reports run to June 30, 2026.

Lobbying reports ask for the government posts a lobbyist has held. At least 317 people named since 2021 as lobbyists for 26 AI and tech companies and groups have listed a job with someone who was a member of Congress on November 26, 2026. Some listed it in a report from before 2021. Lobbyists must also report their own campaign gifts twice a year. Put together, the records show that 179 of them, or 56%, gave to a former boss. The gifts add up to $1,286,115.

Former bosses did far better than other members. The 317 people have 390 ties to a former boss. The lobbyist gave in 203 of them, or 52%. The same lobbyists gave to 10.5% of the other members of the same party and chamber. For 100 lobbyists, a former boss received more from them than any other member.

Senator Mitch McConnell has 11 former aides on the list, and all 11 gave, $68,700 in all. Representative Steve Scalise got the most money: $204,600 from nine of 12. All five who worked for Senator John Cornyn gave, $90,650 in all. The largest sum from one person is $51,000, to Scalise in 14 gifts from March 2022 to June 2026. An outside firm's reports name that lobbyist for Intel.

Both parties show the pattern: a gift in 106 of 190 ties to Republicans and 97 of 198 to Democrats. By company, 29 of 57 named for Amazon gave to a former boss, 31 of 48 for Google, 24 of 43 for Meta, 9 of 13 for OpenAI and 7 of 12 for Anthropic. Anthropic made the AI model that helped prepare this page.

Most sums are modest: half of the 203 come to $3,500 or less over five and a half years. People often give to those they know and agree with.

**[What this page does not show](LIMITS.md)**

## How it was counted

Members are those on the November 26, 2026 roster. Internships and clerkships alone were left out. A committee job counts when the report names the member. A gift counts when the lobbyist reported it as a campaign gift of their own to the member's campaign, leadership fund or joint fundraising committee. Company, PAC and party committee lines were left out, as were gifts for several members at once. The 317 include 57 people who reported no gift to any member on that roster. Among the other 260, 69% gave to a former boss.

## Sources

- [Lobbying reports with past posts, federal lobbying register](https://lda.gov/filings/public/filing/search/)
- [Twice-yearly gift reports of lobbyists (LD-203)](https://lda.gov/filings/public/contribution/search/)
- [The law on what lobbyists must report, 2 U.S.C. 1604](https://www.law.cornell.edu/uscode/text/2/1604)
- Every tie, with the gift total and links to the reports: [the table](tables/lobbyists_and_old_bosses.csv)

## How to check it

From this folder, with [these packages](build/requirements.txt):

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

The first line counts every number on the picture and in the main text again from the tables and draws the picture a second time.

- [former_bosses.csv](tables/former_bosses.csv)
- [gifts_to_members.csv](tables/gifts_to_members.csv)
- [lobbyists_and_old_bosses.csv](tables/lobbyists_and_old_bosses.csv)
- [members.csv](tables/members.csv)
- [sources.tsv](sources.tsv): the papers with their addresses and hashes
