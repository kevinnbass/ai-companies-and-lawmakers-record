# Schumer asked about conflicts around OpenAI. He left out his daughter's job.

![The letter of December 20, 2026 to the Justice Department with the words "a conflict of interest" marked, the typed name Charles E. Schumer, and below it the public profile of Jessica Schumer, Head of Northeast Policy and Partnerships at OpenAI. 0 of 40 statements mention the job.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

On December 20, 2026 Senator Chuck Schumer and three other Democrats asked the Justice Department to evaluate whether Nvidia's role as financier to the AI industry poses "a conflict of interest". The letter's example is OpenAI. His daughter Jessica Schumer works there. The letter doesn't say so, and neither does any of 40 statements on AI, chips or data centers by him and his office from September 9 to December 23, 2026.

## What speaks against it

1. **No Senate rule made him tell.** The Senate's yearly disclosure asks for a senator's own income and the sources of a spouse's income. It doesn't ask where a child works. The words stand below.
2. **The letter is hard on OpenAI.** It calls the company "the perpetrator" of an intrusion at Hugging Face and writes of "basic technical and operational security lapses".
3. **Her work is with the states.** The American Prospect wrote on September 11, 2026 that she "was hired for Northeast operations at the state level".
4. **The job was public.** At least three outlets had reported it in September 2026, more than three months before the letter.
5. **Four senators signed.** Elizabeth Warren's office published the letter, and her name stands first.
6. **He speaks of his family in public.** In a speech on December 6, 2026 he thanked them. He named no employer.

## The letter

[Letter to the Justice Department, December 20, 2026](https://www.warren.senate.gov/wp-content/uploads/2026/12/2026.12.20-Letter-to-DOJ-re-NVIDIAs-Acquisition-of-Hugging-Face.pdf), seven pages with 28 footnotes, published December 21 with [a release](https://www.democrats.senate.gov/newsroom/press-releases/leader-schumer-and-senators-warren-cantwell-and-schiff-call-on-doj-to-scrutinize-nvidias-acquisition-of-hugging-face-and-block-transaction-if-it-finds-violations-of-antitrust-law). Signed by Elizabeth Warren, Charles E. Schumer, Maria Cantwell and Adam B. Schiff. It is about Nvidia's plan to buy Hugging Face, "the artificial intelligence (AI) industry's primary platform for developing and distributing open-source and open-weight AI models, datasets, and applications".

Page 6, the passage with the sentences before the one on the card:

> "NVIDIA's proposed acquisition of Hugging Face would mean that the owner of the victim of the intrusion—Hugging Face—would also be a major investor in the perpetrator—OpenAI. NVIDIA invested $30 billion in a March 2026 OpenAI financing round, and is currently in discussions to provide a $250 billion backstop to help fund one of OpenAI's new data centers. NVIDIA's role as the "[b]anker to the AI [b]oom" thus not only gives it substantial financial leverage over the industry and its competitors, but also may distort incentives for companies to hold each other accountable for negligent or unsafe behavior. We urge DOJ to evaluate whether NVIDIA's role as financier to the AI industry, along with its business incentives to increase overall AI deployment and therefore demand for compute, pose a conflict of interest impeding serious incident investigation and accountability for companies enabling unsafe testing and development."

Then comes the conclusion. Her name, the word "daughter" and the word "relative" stand nowhere in the letter, its footnotes or the release.

## The job, and who reported what

| Day | Who | Words |
| --- | --- | --- |
| August 11, 2026 | [The American Prospect](https://prospect.org/2026/08/11/mamdani-schumer-lobbying-new-york-city-council-amazon-delivery-drivers/) | "has worked at Amazon since 2020" |
| September 5, 2026 | Axios | The first report of the hire, by the credit in the Prospect. The day comes from [a citation](https://en.wikipedia.org/wiki/Jessica_Schumer). |
| September 7, 2026 | [Washington Examiner](https://www.washingtonexaminer.com/policy/technology/4715947/openai-hires-chuck-schumer-daughter-regulatory-talks/) | "is said to be joining OpenAI to handle the company's government outreach and partnerships in the Northeast" |
| September 11, 2026 | [The American Prospect](https://prospect.org/2026/09/11/openai-chuck-schumer-daughter-amazon/) | "oversee policy and partnerships across the Northeast" |
| December 18, 2026 | [The American Prospect](https://prospect.org/2026/12/18/mamdani-beats-amazon-delivery-protection-act-new-york/) | "in October left Amazon and began working as a New York–based lobbyist for OpenAI" |
| no day | Her public profile on LinkedIn | "Head of Northeast Policy and Partnerships at OpenAI" |

**Before that, Amazon.** New York City's [lobbying register](https://data.cityofnewyork.us/d/fmf3-knd8) names Jessica Schumer for Amazon.com Services LLC in all six reports of each year from 2020 to 2025, 36 reports, and in one registration for 2026. [Every record](tables/amazon_in_the_city_register.tsv). The city's register shows no entry for her with OpenAI.

## The 40 statements

| Kind | Number |
| --- | ---: |
| Senate floor, one for each day he spoke on it | 19 |
| Releases, statements, letters, interviews, press conferences and one speech | 21 |
| **Together** | **40** |
| Name OpenAI | 1, the letter |
| Name her job | **0** |

[All 40 with day and address](tables/the_40_statements.tsv).

**The rule.** From September 5 to December 31, 2026: every day on which he spoke in the Senate on AI, chips or data centers counts once, and so does each press appearance, signed letter, statement and release of his offices that touches them, also in passing. A repost, a letter with its release, and a floor speech with its transcript count as one. Bills he joined (4) and votes (10) say nothing in his words and [stand apart](tables/left_out_of_the_count.tsv). In each saved text we searched for her first name, "daughter" and "OpenAI".

**On December 18, 2026** he said of the Democrats' bills for the next Congress: ["Of these, putting guardrails on AI must be our highest priority."](https://www.democrats.senate.gov/news/press-releases/transcript-as-democrats-prepare-to-take-the-majority-leader-schumer-lays-out-vision-to-fight-for-affordability-and-accountability-in-the-120th-congress)

## What a senator has to report

[Instructions of the Senate Ethics Committee, March 2026](https://www.ethics.senate.gov/wp-content/uploads/2026/07/acfec831-2c03-4c3b-a020-e914de75a5b0-cy25-fd-instructions.pdf), page 18, on earned income:

- "Reporting individuals" are "You and your spouse."
- "For your spouse, you are only required to report sources of earned income and non-investment income aggregating $1,000 or more from any one source."
- "You are not required to report earned income for your dependent children."

A grown child who isn't a dependent isn't asked about at all.

## How to check it

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

It needs Python 3.11 or later and [Pillow](build/requirements.txt). It counts the tables again and draws the card again. Success ends with `count: PASS`. [Addresses, days and file hashes](sources.tsv).
