# Anthropic's Clark told Congress of a confession. It was an estimate.

![A card with two passages. Above, Jack Clark's sentence to a House committee of September 10, 2025, with "Earlier this year," "admitted" and "4x compute disadvantage" marked yellow. Below, the interview that the sentence links to, of July 17, 2024, with "a training efficiency gap. We estimate" and "four times more computing power needed" marked.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

Jack Clark is a co-founder of Anthropic and was its head of policy. DeepSeek is a Chinese AI company, and Liang Wenfeng is its founder.

## What Congress was told

[Clark's written answers to the House Select Committee on the Chinese Communist Party, September 10, 2025](https://docs.house.gov/meetings/ZS/ZS00/20250625/118428/HHRG-119-ZS00-20250625-QFR001.pdf), page 3:

> Earlier this year, DeepSeek founder Liang Wenfeng admitted that the company operates at a 4x compute disadvantage, with limited access to high-end chips serving as their primary constraint.

The words "founder Liang Wenfeng" carry a link. It leads to [ChinaTalk's translation of an interview with Liang](https://www.chinatalk.media/p/deepseek-ceo-interview-with-chinas). [Both links on Liang in the document](tables/the_links.tsv).

## What the interview says

ChinaTalk's page is from November 27, 2024, and says that the interview was "originally published this past July on a 36Kr sub-brand". [The Chinese text on LessWrong](https://www.lesswrong.com/posts/kANyEjDDFWkhSKbcK/two-interviews-with-the-founder-of-deepseek) carries its date, July 17, 2024. Asked where the gap to the best models abroad comes from, Liang said:

> First of all, there's a training efficiency gap. We estimate that compared to the best international levels, China's best capabilities might have a twofold gap in model structure and training dynamics — meaning we have to consume twice the computing power to achieve the same results. In addition, there may also be a twofold gap in data efficiency, that is, we have to consume twice the training data and computing power to achieve the same results. Combined, that's four times more computing power needed.

Later on, asked about raising money:

> Money has never been the problem for us; bans on shipments of advanced chips are the problem.

| | What Congress was told | What the interview says |
| --- | --- | --- |
| When | "Earlier this year" (2025) | July 17, 2024 |
| Who | "the company" | "China's best capabilities" |
| What | "a 4x compute disadvantage", beside limited access to chips | twice for how the models are built and trained, twice for how well they use data |
| How sure | "admitted" | "We estimate", "might", "may" |

[Every quotation with its address](tables/the_words.tsv).

## What speaks against a big reading

1. **Liang did name the chips as the problem,** in the same interview. So the second half of Clark's sentence has a basis there. The number isn't in that answer.
2. **More computing work and fewer chips add up.** Whoever needs four times the computing power for the same result feels a shortage of chips more. Clark can make that argument.
3. **Liang says "we".** DeepSeek is one of the Chinese companies the estimate is about.
4. **The same document has it closer to the interview once.** On page 2 Clark writes of "Chinese labs requiring up to four times more computing power to achieve capabilities equivalent to American labs", there too as a sign of "semiconductor limitations".
5. **Anthropic had used the number before.** [Its letter to the government of April 29, 2025](https://assets.claude.com/7449887b6715e3a35f362b1301e5b5d8a6b116e5.pdf) says that this "could mean Chinese labs need up to four times more computing power to achieve capabilities equivalent to American labs."
6. **The page that Clark linked to was more than nine months old,** and Anthropic's letter of April 2025 takes the number from an article of January 24, 2025. That may be where "earlier this year" comes from. The document doesn't say.
7. **It's one sentence** in six pages of answers.

## How to check it

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

It needs Python 3.11 or later and [Pillow](build/requirements.txt). It looks for each quotation of the page in the table and draws the card again. With `--papers FOLDER` it finds each quotation in its document and the two links in the PDF (that part needs `pdftotext`). Success ends with `count: PASS`. [Addresses, dates and file hashes](sources.tsv).
