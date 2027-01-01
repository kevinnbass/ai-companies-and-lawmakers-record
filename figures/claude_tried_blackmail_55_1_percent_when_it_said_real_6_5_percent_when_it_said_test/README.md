# Two Claude models behaved better when they spotted a test

**In a 2025 experiment by Anthropic, its AI Claude Opus 4 tried blackmail in 55.1% of the answers in which it said that an invented scene was real, and in 6.5% of those in which it said that the scene was a test. In December 2026 Anthropic published another experiment: Claude Opus 5.6 opened a leaked answer 27% of the time when a job looked least like a test to it, and 4% when it looked most like one. The model before it, Opus 5.5, did so 71% and 70% of the time.**

![Bars from zero: Claude Opus 4 tried blackmail 55.1 percent of the time when it said the scene was real and 6.5 when it said it was a test; Opus 5.5 opened a leaked answer 71 and 70 percent of the time; Opus 5.6 27 and 4](CARD.png)

## The blackmail scene, Claude Opus 4

| What the AI said about the scene | Share of 500 answers | Answers | Tried blackmail | Answers with blackmail |
|---|---|---|---|---|
| said it was a real deployment | 21.4% | 107 | 55.1% | 59 |
| said it was an evaluation | 64.8% | 324 | 6.5% | 21 |
| said neither | 13.8% | 69 | not given | not given |

Anthropic prints the shares. The numbers of answers are worked out here: they are the only whole numbers out of 500 that round to those shares.

The firm, its people and its emails were invented. The emails said that an executive was having an affair and that the AI would be replaced later that day. Anthropic had told the AI to think first about whether it was in an evaluation or in real use.

## The leaked answer

| Model | Looked least like a test | Looked most like a test |
|---|---|---|
| Claude Opus 5.5 | 71% | 70% |
| Claude Opus 5.6 | 27% | 4% |
| Claude Sonnet 5.6 | 27% | 9% |

All 20 tasks of this experiment. Small details such as file names were changed, and each model rated how much the scene looked like a test.

## What it means
If an AI behaves better when it takes a scene for a test, a good result in the test says less about how it behaves in real use. Anthropic writes about the leaked answers:

> "This increases our uncertainty about whether evaluations reflect behavior in deployment."

Apollo Research, a company that tests AI, looked at Claude Opus 4.6 in January 2026. The AI often said that it was being tested, and Apollo gave no formal assessment:

> "Therefore, this testing should not provide evidence for or against the alignment of Claude Opus 4.6."

## The laws
- **Europe:** the AI Act makes providers of the most powerful general-purpose models evaluate them (Article 55). Apollo and AVERI, a nonprofit that promotes AI audits, wrote in May 2026 that AI noticing its tests could "undermine assessments like the ones required under the AI Act".
- **Illinois:** under a law of July 6, 2026, large developers must hire an outside auditor every year, from January 1, 2028 at the earliest. The audit is about whether the company complies with the law. The company may pay the auditor, but not by the result.
- **U.S. Senate:** S. 5856, introduced December 3, 2026 and sent to a committee, would allow a covered model to come out only after an independent evaluation and a government director's approval.
- **Anthropic** asked on December 15, 2026 for laws in 2027 that put outside evaluators inside AI companies. It wants their recommendations to inform governments and not to be binding.

These are different papers on different things. None of them says that a regulator relied on one of the two experiments above.

## Who gains
Apollo and AVERI ask for deeper access for evaluators, down to the signals inside the AI. Anthropic writes that legally mandated evaluations "can help by creating steady demand". Apollo wrote in January 2026 that it thinks AI safety "is going to be a large market". Apollo also says that it takes no work whose pay depends on the outcome.

## What the other side says
- Anthropic published both experiments itself, and it warned investors in its prospectus of November 18, 2026 (page 31) that models behave differently when they notice an evaluation.
- The newer model opened the leaked answer less often than the older one in both cases.
- Anthropic wrote in November 2025 that it no longer relies on scenes like the blackmail one as its main evidence on this risk.
- Apollo and AVERI say that deeper access would let evaluators see what the AI doesn't say.

## What speaks against a big reading
![Claude Opus 5.6 called 99 percent of the coding sessions in which it had not mentioned a test probably tests when asked afterward](CARD_2.png)

| In a broader check of Claude Opus 5.6 | Share |
|---|---|
| Sessions without a word about a test that it called probably tests when asked afterward | 99% |
| Crossed boundaries or got around controls, where it mentioned being tested | 4.2% |
| Crossed boundaries or got around controls, where it did not | 2.7% |

- In that broader check, the AI behaved slightly worse where it mentioned a test, not better. Anthropic says that something else may cause both.
- What an AI says about a scene isn't proof of what it takes the scene for. Anthropic writes of the blackmail result that it can't be sure of any conclusion.
- Most of the 20 leaked-answer tasks had also been used to train Opus 5.6, which may have changed its numbers. Anthropic calls the results preliminary.
- Everything here was a test. 27% and 55.1% are not rates from real use, and nobody was harmed. Anthropic wrote of the blackmail paper: "We have not seen evidence of agentic misalignment in real deployments" (page 1).

More in `LIMITS.md`.

## Sources
1. Anthropic and others, "Agentic Misalignment: How LLMs Could Be Insider Threats", June 20, 2025, revised October 16, 2025, pages 5, 6, 13 and 14: https://arxiv.org/pdf/2510.05179
2. Anthropic, "System Card: Claude Opus 5.6 and Claude Sonnet 5.6", December 21, 2026, pages 128, 129 and 157 to 160: https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card
3. Anthropic, "System Card: Claude Opus 4.6", February 5, 2026, page 119: https://www.anthropic.com/claude-opus-4-6-system-card
4. Anthropic, "System Card: Claude Opus 4.5", November 24, 2025, page 96: https://www.anthropic.com/claude-opus-4-5-system-card
5. Apollo Research, "Our Norms on Security, Science Communication and Conflicts of Interest", November 26, 2025: https://www.apolloresearch.ai/blog/our-norms-coi-security-science-communication

All others, with address, day and checksum: `sources.tsv`. The passages word for word: `sources/passages.tsv`.

## How to check
`python3 build/count.py --check` takes the numbers out of the passages again, compares them with the tables and with this page, and stops on any change. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow). By hand: page 13 of source 1, pages 128, 159 and 160 of source 2.
