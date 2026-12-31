# Claude can be taken from you. An AI that you own cannot.

![The print of page 11 of Anthropic’s framework of June 2026. Marked yellow in the last of three remedies: “restrict usage of, and access to, already-deployed models”. Below it Dario Amodei in July 2026: “once weights are released they cannot be withdrawn”.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

In June 2026 Anthropic, the company behind Claude, published [a framework for AI rules](https://www-cdn.anthropic.com/files/4zrzovbb/website/0a58d567024a8b448ff15158ebc3625328dfcc1f.pdf). One option in it: in extreme cases, a government agency could restrict AI models that are already out. With an AI that you rent, the company can carry that out. With an AI that you downloaded, no company can reach your copy.

Open-source AI means here an AI whose file, the model weights, anybody can download and run. Anthropic calls such models "open-weights models".

## The passage, and what is around it

**The goal, page 10:** "Ultimately, there should also be a way to block or deter deployment of models that pose significant catastrophic risks."

**How firm it is, page 10:** "There is much room for debate on how best to accomplish this, while avoiding overly broad or heavy-handed regulatory power. Recognizing the difficulty of this topic, we lay out a range of options for policymakers. Policymakers could begin with a lighter-touch model and revisit that choice as model capabilities advance and the independent evaluation ecosystem matures."

**The list, page 11,** under the heading "POSSIBLE APPROACHES TO ESTABLISHING AUTHORITY TO BLOCK OR DETER UNSAFE MODELS". "Where a violation has occurred, the Agency may pursue remedies including:"

1. "Fines for deployment of models with inadequately mitigated risks."
2. "Prohibitions on deployment of further covered models until the developer corrects the violations."
3. "In extreme cases, requirements to restrict usage of, and access to, already-deployed models as needed to reduce catastrophic risks."

The framework wants the goal. The third remedy is one possible way to it.

**The brakes, page 12.** One option is a court: "Rather than having the authority to impose remedies directly, the Agency may pursue them only by initiating a lawsuit seeking the appropriate remedies." And: "The remedies and safeguards specified above can be mixed and matched to achieve different tradeoffs".

## Who has the switch

| | An AI you rent (closed) | An AI you own (open, downloaded) |
| --- | --- | --- |
| Can the company ban your account? | yes | no account is needed to run the file |
| Can the company withdraw the model? | yes | no, not the copies that are out |
| Can the company end new downloads or new access? | yes | yes, from its own site. Others can pass copies on |
| Can a law forbid you to use it? | yes | yes. That is an order to you, not a switch |

The table is ours. [Where each row comes from](tables/who_has_the_switch.tsv).

**The head of Anthropic says it, too.** [Dario Amodei, July 27, 2026](https://www.anthropic.com/news/position-open-weights-models), on open models: "it is very difficult to apply guardrails to them or monitor their usage, and once weights are released they cannot be withdrawn". On its own service Anthropic is "identifying and banning accounts that use our models in this way" (footnote 4, on companies that copy Claude's abilities).

**The UK's AI Security Institute,** [July 17, 2026](https://www.aisi.gov.uk/blog/how-far-behind-the-frontier-are-leading-open-weight-models-on-cyber): "The same openness underpinning these benefits precludes many of the safety measures that closed model developers can use to detect and disrupt misuse, iterate on safeguards as vulnerabilities emerge, control user access and withdraw models."

**A Senate bill has a similar power.** [S. 5856](https://www.govinfo.gov/content/pkg/BILLS-119s5856is/xml/BILLS-119s5856is.xml) of December 3, 2026, section 10: a new federal office could order a developer to "restrict or recall continued deployment of an artificial intelligence model if necessary to address the identified risk", upon a written finding "that an imminent risk of severe harm exists and that delayed action would materially impair prevention or containment" of that risk. No document here ties the bill to Anthropic.

[Every quotation with its page and address](tables/the_words.tsv).

## What speaks against a big reading

1. **It is an option, not a demand.** The heading says "possible approaches", and the text says that lawmakers could begin with something lighter.
2. **It would bind Anthropic first.** The rules are for developers above a high line: more than 10^25 training operations, and more than $500 million a year in AI revenue or more than $1 billion a year in AI research. Anthropic offers a power over companies like itself. Most makers of open models are smaller than that.
3. **Only after a violation.** The agency would need one of four listed findings, among them that a model poses a significant risk of catastrophe.
4. **Courts.** Among the safeguards that the framework offers are a lawsuit as the only way to a remedy, and quick review by a judge.
5. **Anthropic says that it never asked for a ban.** Amodei: "Anthropic has never advocated for a ban on open-weights models." In the same essay Amodei calls open models without dangerous capabilities "a public good".
6. **An order can still do something about an open model.** It can stop the maker's own downloads and the companies that offer the model online. It can't reach the copies that people have.
7. **That a dangerous AI can't be called back is also the argument for testing it first.** Amodei makes it in the same essay: "All sufficiently capable models, open and closed, should go through mandatory safety testing."
8. **Renting has a good side.** A company that can withdraw a model can also repair it for everybody at once.

## How to check it

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

It needs Python 3.11 or later and [Pillow](build/requirements.txt), and compares the saved card with a freshly drawn one. To draw the card and its two previews again, run `python3 -IB build/draw_card.py`; our words and Amodei's are in that file, the fonts are in `build/fonts`, and the passage is two cuts from the print of page 11, [the heading](build/page11_heading.png) and [the remedies](build/page11_remedies.png). `python3 -IB build/draw_card.py --cut FRAMEWORK.pdf` cuts them out of the PDF again (it needs `pdftoppm`). With `--papers FOLDER`, the folder of the saved documents named in [sources.tsv](sources.tsv), it finds every quotation in its document and counts how often the framework names open models. That step needs `pdftotext`. Success ends with `count: PASS`.

Another version of the card: [CARD_v2.png](CARD_v2.png), [in words](ALT_v2.txt), [its program](build/draw_card_v2.py).
