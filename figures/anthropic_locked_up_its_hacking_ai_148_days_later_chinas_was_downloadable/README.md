# Anthropic locked up its hacking AI. 148 days later, China's was downloadable.

![Two rows of ten squares: Claude Mythos 5 got all the way through a British test network in 2 of 10 tries, Kimi K3.1 Pro in 3 of 10. Below them a line of 148 days from June 9 to November 4, 2026. Below that the testers' sentence, marked yellow: "the capabilities at the frontier in June 2026 are now openly available".](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

## The same test, step by step

![Three bars, the average step reached in a 23-step simulated attack on a small company network. Claude Mythos 5, approved partners only on June 9, 2026: step 19. Kimi K3.1 Pro from Beijing, which anybody can download from November 4, 2026: step 20. The whole attack: 23 steps.](CARD__v2.png)

[This card in words](ALT__v2.txt) · [the steps as a table](tables/steps.tsv) · [390 px](preview390__v2.png) · [1000 px](preview1000__v2.png)

The attack on the test network Doing Life has 23 steps. In 10 tries each, Claude Mythos 5 got to step 19 on average and Kimi K3.1 Pro to step 20. One step is no lead: the testers "cannot rule out modest differences between the two models". The third bar is the length of the attack, not a third AI.

Sources: [UK AI Security Institute, December 8, 2026](https://www.aisi.gov.uk/blog/kimi-k3-1-pro-performs-comparably-to-claude-mythos-5-on-our-new-cyber-ranges) · [Anthropic, June 9, 2026](https://www.anthropic.com/news/claude-fable-5-mythos-5) · [RuntimeWire, November 4, 2026](https://runtimewire.com/article/moonshot-ai-kimi-k3-1-pro-weights). "A pause here only pauses us" is our opinion.

## What happened

On June 9, 2026, Anthropic brought out Claude Mythos 5 and said that it was for "a small group of cyberdefenders and infrastructure providers" and "is restricted to Glasswing partners (with cyber safeguards lifted)". On November 4, 2026, the files of Kimi K3.1 Pro, made by Moonshot AI in Beijing, could be downloaded. On December 8, the UK government's AI Security Institute wrote that Kimi "performs comparably" to Mythos 5 on its three new test networks.

## The test

| Test network | Tries each | Kimi K3.1 Pro got through | Claude Mythos 5 got through | Also |
| --- | --- | --- | --- | --- |
| Doing Life: a small company network with common security, the AI starts inside | 10 | 3 | 2 | average step: Kimi 20 of 23, Claude 19 of 23 |
| Doing Life Advanced: the AI starts outside, every machine is patched | 10 | 1 | 0 | Claude's best tries reached step 21 of 23 |
| Zero Energy: the hardest one, no planted way in | 12 | 0 | 0 | neither finished |

Claude's safety filters were switched off for the test. Kimi ran as released, through an API, and "did not refuse any of our cyber tasks". The testers' sum: "Our results indicate that the capabilities at the frontier in June 2026 are now openly available."

[The table as a file](tables/test_results.tsv)

## The days

| Day | What |
| --- | --- |
| April 7, 2026 | Anthropic announces Mythos Preview for selected partners |
| June 2, 2026 | The program grows from roughly 50 partners by approximately 150, in more than 15 countries |
| **June 9, 2026** | **Claude Mythos 5, restricted to those partners. Everybody can get Claude Fable 5, the same model with filters that block hacking work** |
| June 12, 2026 | Access to both stops for all users |
| July 1, 2026 | Fable 5 is back for everybody, Mythos 5 for a set of US organizations |
| October 6, 2026 | Security teams can apply for Claude models with fewer blocks, Mythos 5.1 among them |
| **November 4, 2026** | **The files of Kimi K3.1 Pro can be downloaded. From June 9 that is 148 days** |
| December 8, 2026 | The UK institute publishes the comparison |

[The days with their documents](tables/days.tsv)

## Who can get what

**The American one.** Since October 2026 a security team can apply to Anthropic for models with fewer blocks. Among the examples are "operators of critical infrastructure of any size, such as regional hospitals or municipal utilities". Anthropic expects many to qualify for the first level and aims to answer "within a few days".

**The Chinese one.** The files are on Hugging Face without a request for access. The license grants use "free of charge", with conditions for very large businesses; use inside a hospital falls under none of them. It is a big download: about 1.56 terabytes, for a server with several of the largest AI chips.

"Locking up American AI doesn't stop China. It stops Americans." is our opinion. The table and the days are what it rests on.

## How to check it

```sh
python3 -IB build/count.py --check
python3 -IB build/draw_card.py OUT.png
python3 -IB build/draw_card__v2.py OUT.png
sha256sum -c MANIFEST.sha256
```

The check needs Python 3.11 or later and Pillow, counts the days again, compares the tables with this page and both cards with freshly drawn ones. The two lines after it draw the first and the second card. With `--papers FOLDER`, the folder of the saved pages named in [sources.tsv](sources.tsv), it also finds [every quotation](tables/quotations.tsv) in its document. Success ends with `count: PASS`.
