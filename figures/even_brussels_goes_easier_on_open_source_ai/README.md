# Even Brussels goes easier on open-source AI.

![Article 53(2) of Europe's AI law in large type, with the words marked that spare free and open-source models two duties, and the sentence that ends the break at systemic risk. Above it two bars: four duties for the maker of a closed general-purpose model, two for the maker of a free open one below the most powerful.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

The European Union's AI law lists four duties for whoever puts a general-purpose AI model on the market there. A closed model, the kind that you rent, owes all four. A free open one, the kind that you can download, owes two. That holds below the most powerful models.

## The count

From [the AI Act, Regulation (EU) 2024/1689 of June 13, 2024](https://eur-lex.europa.eu/eli/reg/2024/1689/oj).

| Article | Duty | Closed model | Free open model |
| --- | --- | :---: | :---: |
| 53(1)(a) | A technical file for regulators | owes | **spared** |
| 53(1)(b) | Documentation for companies that build on it | owes | **spared** |
| 53(1)(c) | A policy to follow copyright law | owes | owes |
| 53(1)(d) | A public summary of the training data | owes | owes |
| **Article 53** | **The four duties** | **4** | **2** |
| 54(1) | A representative in the EU, for makers from outside the EU | owes | **spared** |

[The table with the law's words for each duty](tables/duties.tsv) · [Every quotation with its article](tables/the_words.tsv)

## The words that do it

**Article 53(2):** "The obligations set out in paragraph 1, points (a) and (b), shall not apply to providers of AI models that are released under a free and open-source licence that allows for the access, usage, modification, and distribution of the model, and whose parameters, including the weights, the information on the model architecture, and the information on model usage, are made publicly available. This exception shall not apply to general-purpose AI models with systemic risks."

**Article 54(6),** on the representative: "The obligation set out in this Article shall not apply to providers of general-purpose AI models that are released under a free and open-source licence that allows for the access, usage, modification, and distribution of the model, and whose parameters, including the weights, the information on the model architecture, and the information on model usage, are made publicly available, unless the general-purpose AI models present systemic risks."

**The reason, recital 102:** "General-purpose AI models released under free and open-source licences should be considered to ensure high levels of transparency and openness if their parameters, including the weights, the information on the model architecture, and the information on model usage are made publicly available." Recital 104 builds the exceptions on that.

## What speaks against a big reading

1. **The break ends at the most powerful models.** A model with "systemic risk" owes all of it, open or closed, and article 55 adds more: testing, reducing risks, reporting serious incidents, cybersecurity. Article 51(2) presumes that a model belongs there when its training took more than 10^25 computing operations. The Commission can also name a model below that line, and a maker can argue that its model above the line does not belong there (article 52).
2. **Two duties stay.** Recital 104 says why: a free licence does not necessarily show what a model was trained on or how copyright was followed. The exception "should not concern the obligation to produce a summary about the content used for model training and the obligation to put in place a policy to comply with Union copyright law".
3. **Being downloadable is not enough.** The licence has to allow access, use, changes and passing on. The weights, the architecture and the information on use have to be public.
4. **It has to be free.** Recital 103 takes out "AI components that are provided against a price or otherwise monetised", paid support included.
5. **Other rules stay for both.** Article 53(3): makers "shall cooperate as necessary with the Commission and the national competent authorities". The count is of the list in article 53(1), not of every duty in the law. Whoever builds a high-risk product on an open model has the duties for that product.
6. **It is about paperwork, not about safety.** Recital 104 calls these duties "transparency-related requirements".

## Is it still the law?

The chapter with articles 53 and 54 applies since August 2, 2025. Models that were on the market before that day have until August 2, 2027 (article 111). [The amending Regulation (EU) 2026/1744 of July 8, 2026](https://eur-lex.europa.eu/eli/reg/2026/1744/oj) changes many articles of the AI Act, but not 51, 53 or 54. [The Commission's page for article 53](https://ai-act-service-desk.ec.europa.eu/en/ai-act/article-53) showed the same words on December 30, 2026.

## How to check it

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

It needs Python 3.11 or later and [Pillow](build/requirements.txt), counts the duties again and draws the card again. To draw the card and its previews once more from [the table of duties](tables/duties.tsv) and [the law's words](tables/the_words.tsv): `python3 -IB build/draw_card.py --write`. With `--papers FOLDER`, a folder with the saved documents of [the source list](sources.tsv), it also reads article 53 itself: it counts the duties in paragraph 1, takes the spared ones from paragraph 2, and finds every quotation. Success ends with `count: PASS`.

Another version of the card: [two piles of paper, one sheaf for each duty](CARD_v2.png), [in words](ALT_v2.txt), [its program](build/draw_card_v2.py).
