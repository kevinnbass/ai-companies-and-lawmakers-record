# Anthropic backs a law that could hold back AI you can download.

![Three parts. Above, Dario Amodei on X on December 30, 2026: Anthropic is "broadly supportive of legislation which ties the amount of available AI R&D compute to clear security milestones or standards". In the middle, what Anthropic says of its own security work: over 18,000 problems fixed, its next AI put off by at least six weeks, over 100 more people moved. Below, a table: the files of a closed model are locked up, those of an open model are with everybody.](CARD.png)

**A new card, one point only:**

![Anthropic backs a law that could hold back AI you can download](CARD__v3.png)

[That card in words](ALT__v3.txt). Draw it again: `python build/bigcard.py build/card_v3.json CARD__v3.png`.

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

The more security milestones a company passes, the more computing power it may use: that is the kind of law Dario Amodei says Anthropic is "broadly supportive" of. The staircase on the second card is our drawing of that sentence, and where each kind of AI stands on it is our conclusion. It has no numbers, because the sentence has none.

An open model is an AI that anybody can download, change and run. Computing power, or compute, is what the next AI is built with.

## What Anthropic said

**November 2026**, [Dario Amodei, "We Must Pace the Frontier, Part 2"](https://darioamodei.com/post/we-must-pace-the-frontier-part-2). Two ways for a law to slow AI down across the industry: "(a) limiting the amount of compute that can be used for AI capabilities R&D" and "(b) blocking the training or deployment of models that reach certain capability thresholds without corresponding improvements in safety and security." And: "Although I remain open to both, I am currently more enthusiastic about (b)".

**December 30, 2026**, [Dario Amodei on X](https://x.com/DarioAmodei/status/2138418069097906601): "Anthropic is also broadly supportive of legislation which ties the amount of available AI R&D compute to clear security milestones or standards, as a way of incentivizing stronger security across the industry."

## Anthropic is already at work on its own security

In the same post on X: "we know that our security needs to get much, much stronger in the near future." In the essay of November:

- "We therefore delayed the pretraining of our next model by at least six weeks, from November to January, primarily in order to give us time to improve the security guarding its model weights and the quality of its alignment."
- "We have found and fixed over 18,000 security issues in Anthropic's internal systems."
- "In recent months we moved dozens of technical employees, primarily from RL, pretraining, and inference (the key capability teams) to alignment, security, monitoring, and safeguards projects for the indefinite future, and we are now moving over 100 more."

## And an open model?

| | Closed model | Open model |
| --- | :---: | :---: |
| Where are its files? | locked up | with everybody |
| Can somebody steal them? | yes | no need to |
| What would a lock on them do? | keep thieves out | end the openness |

The table is ours. The maker of an open model gives the files away on purpose, so a rule that asks for a lock on them doesn't fit it. Neither the post nor the essay says what the test for an open model would be.

[Every quotation with its address](tables/the_words.tsv).

## What speaks against a big reading

1. **Only for the front.** Amodei in November: "I think these rules should only apply to companies which are at, or at least relatively close to, the frontier of AI capabilities."
2. **"Broadly supportive".** The post names no bill and no number.
3. **Security is more than the files.** A standard could ask for guards against spies inside or against attacks on a company's own systems. An open developer can meet those.
4. **It would bind Anthropic, too.** The post says that more security is right "even if it slows down model development."
5. **Not against open models.** Amodei wrote in July 2026 that "Anthropic has never advocated for a ban on open-weights models."

## How to check it

`python3 -B build/count.py --check` compares the table, the page and every pixel of the card.

## Another version of the card

[CARD_v2.png](CARD_v2.png) shows Amodei's sentence as a staircase, with its words in [ALT_v2.txt](ALT_v2.txt). The program is [build/draw_card_v2.py](build/draw_card_v2.py).
