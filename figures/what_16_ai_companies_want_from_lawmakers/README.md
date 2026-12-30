# On 14 kinds of bills, 16 AI companies show a view in at least 139 of 224 cases, and a flat no in 22

![16 AI companies on 14 kinds of bills](CARD.png)

[The picture in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [430 px](preview430.png) · [1000 px](preview1000.png)

**Question:** Which AI laws do the big AI companies want, and which do they not want?

We read statements, letters to agencies, hearing records, state registers and lobbying reports up to December 17, 2026. In 52 more cases a company lobbied or spoke without a side we could find.

Thirteen of the 16 want public money and twelve want help with training or visas. None is flatly against either. Seven are against duties to rights holders, such as asking consent before training on their works. None is plainly for them. Chip controls and duties for the largest models divide the companies.

**Three surprises**

- OpenAI told the Senate in 2023 it would require independent audits, in March 2025 offered to work with the government on risks and testing on a "purely voluntary and optional basis", without a word on required audits, and has asked for yearly outside audits since June 2026. Glad in May 2025 that a chip rule was withdrawn, it backed three bills for tighter controls in November 2026.
- In 2026 Google registered against Nebraska's LB 1083, on frontier models and chatbots. That June it proposed a federally overseen body and wrote that audits "could be required".
- No company is flatly against a federal bar on state AI laws. Six are for it; for three of them (Microsoft, Nvidia, AMD) that rests on one spoken remark. Anthropic and OpenAI want a full federal law with it. Andreessen Horowitz would leave harmful uses to the states.

**A view in public, no side in the report.** In 115 of the 139 cases with a view, lobbying lines on the same subject also state no side. In June 2026 Oracle attacked the Remote Access Security Act on its website; its lobbying report names the bill and no side. The federal form does not ask for one.

**Company by company**

- **Anthropic** (it made the AI that did this count): for tighter chip controls and required testing; against duties to rights holders.
- **OpenAI:** six yes, six mixed; against a Colorado bill on AI decisions.
- **Google:** mixed on seven; against more liability for developers.
- **Meta:** called California's SB 53 "a positive step" in 2025, opposed Nebraska's LB 1083 in 2026; for a federal bar.
- **Microsoft:** ten yes, the most; it wants government able to halt a dangerous model.
- **Amazon:** three no; two of them are known only from Hawaii's register.
- **Apple:** for privacy law; against a Montana law on likeness.
- **Nvidia:** attacked chip limits in 2025; in December 2026 supported "many elements" of two bills.
- **AMD:** "happy to see" the 2025 chip rule withdrawn, though "some restrictions are necessary".
- **Intel:** wants chip rules reviewed and factory tax credits extended.
- **xAI:** with its sister company X, sued California, Colorado and Minnesota over AI laws; it dropped the Colorado suit on Dec. 18.
- **Palantir:** for strict chip limits on China and more AI in government.
- **IBM:** wants rules on uses, not on the technology.
- **Oracle:** two views: against two chip limits (it calls export controls in general "an essential tool") and, in 2017, for more liability for websites.
- **Salesforce:** six yes, no flat no.
- **Andreessen Horowitz:** wants rules mainly on harmful uses; would accept some disclosure duties for base models.

**[What this page does not show](LIMITS.md)**

## How it was counted

Of 2,961 lines of evidence, only a company's own words, a register entry or a supporters' list naming it could give a side. Newer words count before older ones. A press report counts only for the company's words in it. The rule is the same for every company.

## Sources

- OpenAI: [2023 hearing](https://www.govinfo.gov/content/pkg/CHRG-118shrg52706/html/CHRG-118shrg52706.htm), [March 2025 letter](https://files.nitrd.gov/90-fr-9088/OpenAI-RFI-2025.pdf), [May 2025 hearing](https://www.govinfo.gov/content/pkg/CHRG-119shrg61426/html/CHRG-119shrg61426.htm), [June 2026 blueprint](https://cdn.openai.com/pdf/25752ecb-0e5c-47f9-b9e4-c0f4d76f8d3d/a-blueprint-for-a-federal-framework.pdf), [chip bills](https://openai.com/index/combatting-adversarial-distillation/)
- Google: [Nebraska register](https://nebraskalegislature.gov/FloorDocs/Current/PDF/Lobby/activity_final_by_bill.pdf), [June 2026 paper](https://publicpolicy.google/resources/a-pragmatic-approach-to-ai-governance-in-america.pdf)
- Oracle: [statement](https://www.oracle.com/news/announcement/blog/how-we-win-2026-06-03/), [lobbying report](https://lda.gov/filings/public/filing/4681ca24-21ad-483c-9501-161518330b60/print/)
- Meta: [SB 53](https://fortune.com/2025/09/30/california-landmark-ai-safety-law-sb-53-newsom-signs-silicon-valley-protect-whistleblowers/)
- Andreessen Horowitz: [December 2025 paper](https://a16z.com/a-roadmap-for-federal-ai-legislation-protect-people-empower-builders-win-the-future/)
- All others: [the table](tables/evidence_lines.csv)

## How to check it

From this folder, with [these packages](build/requirements.txt):

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

The first line counts every number on the picture and in the main text again from the tables and draws the picture a second time.

- [all_224_cases.csv](tables/all_224_cases.csv)
- [evidence_lines.csv](tables/evidence_lines.csv)
- [sources.tsv](sources.tsv): the papers with their addresses and hashes
