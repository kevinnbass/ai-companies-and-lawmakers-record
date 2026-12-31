# California can sue you for $5,000 a day if the AI you built doesn't mark its pictures

![Three parts. Above, the number of monthly users an AI needs before the law reaches its maker: 1,000,000 until September 30, 2026, then none. In the middle, a passage of the Senate's analysis of April 2026: the duty should "also fall on those who download and modify open-source systems." Below, a passage of the Assembly's analysis of April 2024 on a harder bill that never became law: it was "effectively banning the release of open-source GenAI systems in California."](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

If you build an AI that makes pictures and share it online, California law says it has to put a hidden mark in them, as far as that is technically feasible. A violation costs $5,000, and each day counts as a new one. Until September 30, 2026 that was only for AI with more than 1 million users a month.

Open-source AI is AI that anybody can download, change and run on their own computer.

California wants every AI picture, video and sound to carry a hidden mark that says which AI made it. A closed company puts the mark in on its own computers. An open model runs on yours.

## The steps

| Day | What happened | In the words of the paper |
| --- | --- | --- |
| March 21, 2024 | [AB 3211](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202320240AB3211) by Assemblymember Buffy Wicks: nobody may give out an AI whose mark others can take out | "A generative AI system provider shall not distribute a generative AI system or make a generative AI system available for use if the system's watermarking functionality can be removed by others." |
| April 16, 2024 | [The Assembly's staff](https://leginfo.legislature.ca.gov/faces/billAnalysisClient.xhtml?bill_id=202320240AB3211) says what that does | "This bill would also prohibit the release of GenAI systems whose watermarking functionalities can be removed, **effectively banning the release of open-source GenAI systems in California**." |
| April 18, 2024 | The sentence is out of the bill, a rule for download sites is in | "Generative AI hosting platforms shall not make available a generative AI system that does not place maximally indelible watermarks containing provenance data into content created by the system." |
| August 2024 | [OpenAI, Microsoft and Adobe back the rewritten bill](https://campustechnology.com/articles/2024/08/27/california-ai-watermarking-bill-garners-openai-support.aspx). It doesn't become law. | |
| September 19, 2024 | A second bill, [SB 942](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202320240SB942) by Senator Josh Becker, becomes law. It is only for the big ones. | "a generative artificial intelligence system that has over 1,000,000 monthly visitors or users" |
| October 13, 2025 | [AB 853](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260AB853) by Wicks: the rule for download sites is law | "A GenAI system hosting platform shall not knowingly make available a GenAI system that does not place disclosures pursuant to Section 22757.3." |
| April 13, 2026 | [The Senate's staff](https://leginfo.legislature.ca.gov/faces/billAnalysisClient.xhtml?bill_id=202520260SB1000) says why the million should go | "The bill removes the user threshold for covered providers to ensure obligations for including disclosures **also fall on those who download and modify open-source systems**." |
| September 30, 2026 | [SB 1000](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260SB1000) by Becker is signed, the million is gone the same day | "a person that creates, codes, or otherwise produces a generative artificial intelligence system that is publicly accessible within the geographic boundaries of the state" |
| January 1, 2027 | The rule for download sites starts | "This section shall become operative on January 1, 2027." |

[The same steps as a table](tables/the_steps.tsv).

## What the law asks for now

The mark has to be "permanent or extraordinarily difficult to remove or tamper with". In front of the whole duty stands "To the extent it is technically feasible". The maker also has to offer a free tool that finds the mark, or to point to somebody else's. A violation costs $5,000, and for a maker each day counts as a new violation. The download sites are not in that sentence on days.

A download site is "an internet website or application that makes available for download the source code or model weights", for money or for free.

The Assembly's staff in 2024, on what a ban would have done: "Banning the use of open-source GenAI would also severely impact the small business community, as training GenAI from scratch is extremely expensive and time intensive."

## What speaks against a big reading

1. **The ban of 2024 never became law.** The committee's staff proposed to strike it, and it was struck.
2. **"To the extent it is technically feasible"** can protect a maker of an open model. How far, the law doesn't say.
3. **"Knowingly".** A download site that doesn't know how a file behaves doesn't break the rule.
4. **Lawmakers gave open source something.** [GitHub, Hugging Face, Mozilla and Black Forest Labs](https://github.blog/news-insights/policy-news-and-insights/github-joins-coalition-advocating-for-fixes-to-california-ai-transparency-act-to-protect-open-source/) asked in June 2026 for changes to the part on licenses. In August a maker got the choice to notify somebody who takes the mark out instead of ending the license, "To account for open-source licensing practices", as the Assembly's staff wrote.
5. **Text is out.** The rule is about pictures, video and sound.

## How to check it

`python3 -B build/count.py --check` compares the table, the page and every pixel of the card. The bills and analyses are on the Legislature's site under the addresses above. For the older versions of AB 3211 choose the version of March 21 or April 18, 2024 there. The two passages on the card are cut out of the staff's own files as the Legislature publishes them.

## Another version of the card

[CARD_v2.png](CARD_v2.png) shows the law's own sentence with the million struck out, with its words in [ALT_v2.txt](ALT_v2.txt). The red line is our marking. The program is [build/draw_card_v2.py](build/draw_card_v2.py).
