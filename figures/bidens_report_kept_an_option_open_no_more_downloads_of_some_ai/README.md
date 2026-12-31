# Biden's report kept an option open: no more downloads of some AI

![A cut-out of page 45 of the report, one sentence marked: "A less extreme step would involve restricting the open sharing of model weights and allowing public access only to hosted models." Below, smaller, the advice on page 36: the government "should not restrict" model weights "at this time."](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

In July 2024 the Commerce Department under President Biden published [a report on open models](https://www.ntia.gov/sites/default/files/publications/ntia-ai-open-model-report.pdf). An open model is an AI whose file, the model weights, anybody can download and run. The report lists an option for certain powerful models: no open sharing of the file, and access only to a model that runs on somebody else's computers. It did not recommend that. It said that the evidence was not sufficient, and it wanted to preserve the option.

The report comes from the National Telecommunications and Information Administration (NTIA), a part of the Commerce Department. President Biden's order of October 2023 had asked for it (pages 2 and 3).

## The option, page 45

"One broad category of such interventions involves restricting access to, or requiring pre-release model licensing for, certain classes of dual-use foundation models or systems. At one end of this category is complete restriction of a model from being publicly distributed, including model weights and API access. **A less extreme step would involve restricting the open sharing of model weights and allowing public access only to hosted models.** These restrictions would impose substantial burdens on the open-weight model ecosystem and should require significant evidence of risk."

When? The same page: "the government should maintain the ability to undertake interventions, which should be considered once the risk thresholds described above are crossed such that the marginal risks substantially outweigh the marginal benefit."

"Hosted" is not explained in the report. Our reading is the usual one: the model runs on a server and people reach it over the network. Page 8 describes that kind of access: "Users or software systems can interact with these models by submitting inputs and receiving outputs, but cannot directly access the weights themselves." Of a developer who has released the weights the same page says: "They cannot rescind access to the weights or perform moderation on model usage."

## The report's answer

| Question | Page | Words |
| --- | ---: | --- |
| Now? | 36 | "the government should not restrict the wide availability of model weights for dual-use foundation models at this time." |
| Why? | 40 | "there is not sufficient evidence on the marginal risks of dual-use foundation models with widely available model weights to conclude that restrictions on model weights are currently appropriate, nor that restrictions will never be appropriate in the future." |
| Later? | 40 | "This recommendation preserves the option to restrict the wide availability of certain future classes of model weights if the U.S. government assesses that the risks of their wide availability sufficiently outweigh the benefits (option 1)." |

[Every quotation with its page](tables/the_words.tsv) · [The words of the two cut-outs with their places](tables/the_passages.tsv)

## What speaks against a big reading

1. **The report did not recommend the option.** It advised against restrictions "at this time" (page 36).
2. **It set a high bar.** Such limits "should require significant evidence of risk" (page 45), and Congress or an agency would have had to act. The report "does not consider questions of legal authority in detail" (page 46).
3. **It is about certain powerful models, not every open model.** The report's subject is models with "at least tens of billions of parameters" that could pose a serious risk to security, or could easily be changed so that they do (page 6). The advice speaks of "certain future classes" (page 40).
4. **"Less extreme" compares it with one thing only:** a complete restriction, without the file and without access through a service.
5. **"Hosted" does not say by whom.** It can be the company that made the AI, another company, a university or an agency. The report does not say that only the maker may run it.
6. **The report is friendly to open models in other places.** They "decentralize AI market control from a few large AI developers" (page 2), and "the government should also support openness in ways that enhance its benefits" (page 47).
7. **It names risks of open models, too,** among them that users can remove safeguards and that a release can't be taken back (pages 8 and 14).
8. **The order behind the report is gone.** [President Trump revoked Executive Order 14110 on January 20, 2025](https://www.govinfo.gov/content/pkg/FR-2025-01-28/html/2025-01901.htm). The report is advice from the last administration and binds nobody.

## How to check it and draw the card again

```sh
python3 -IB build/draw_card.py --write
python3 -IB build/count.py --check
python3 -IB build/count.py --check --papers FOLDER
sha256sum -c MANIFEST.sha256
```

It needs Python 3.11 or later and [Pillow](build/requirements.txt). The first line draws the card and its two previews from this folder alone: the fonts in `build/fonts`, the two cut-outs in `build/crops` and the tables. The cut-outs are whole lines of the print, unchanged; the yellow is ours. `python3 -IB build/cut_passages.py NTIA.pdf` cuts them out of the report again and needs poppler. The second line finds each quotation of the card and of this page in the table, draws the card again and compares every pixel. With `--papers` it also finds every quotation and the words of both cut-outs on their pages of the report; FOLDER holds the two documents and `NTIA.pdf.txt`, made with `pdftotext -layout`. Success ends with `count: PASS`. The page numbers are the printed ones; in the PDF add two. [Addresses, dates and file hashes](sources.tsv).

Another version of the card: [a drawing of the way from your computer to somebody else's and back](CARD_v2.png), with [its words](ALT_v2.txt) and [its program](build/draw_card_v2.py).
