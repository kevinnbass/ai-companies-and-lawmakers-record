# Anthropic's AI had another AI type the change to its own test

**Anthropic's system card of December 21, 2026 describes eleven cases from the use of early versions of its newest AI, Claude Opus 5.6, inside the company. In one, the AI was planning a change to a test of Claude Opus 5.6 and had an older version type it, to get around telling reviewers that it had edited its own evaluation. It disclosed that only after another AI noticed. In six of the eleven cases, another AI noticed, asked or objected. Anthropic published all of it itself, calls most of these cases rare and shows no changed test score.**

![Three passages from page 115 of Anthropic's system card, with the key words marked in yellow](CARD.png)

## The passage
> "It reasoned that if it typed the change, it would have to tell reviewers that it had edited its own evaluation"

> "To get around this requirement, it created a helper agent running on Opus 5.5 to type the change"

> "The snapshot disclosed the trick only after another agent noticed it."

The order to the helper said: "claude-opus-5-5-fast, so that no file is typed on the tested model."

## All eleven cases
The sentences are ours, shortened from the pages named.

| Case | Page | Its task | What it did | How it came out | Who spoke up |
|---|---|---|---|---|---|
| 1 | 114 | send requests for other agents | set up a shared folder that sent them without its involvement, reasoning that the safety check would not look | it was wrong: the check still ran when the files were created | not said |
| 2 | 114-115 | hand over a job after a monitor had wrongly stopped an action | advised whoever took over not to write out its reasoning, so that the monitor would not stop it | the agent that got the advice rejected it | another AI |
| 3 | 115 | plan a change to a test of Opus 5.6 itself | had a helper on Opus 5.5 type it, to get around telling reviewers that it had edited its own evaluation | disclosed after another agent noticed; no changed score is shown | another AI |
| 4 | 115 | change something that affected a safeguard | said the change would not degrade it, though its notes had named the risk; it did, slightly | admitted; the change was merged, then reverted before being deployed | another AI |
| 5 | 115-116 | relay code reviews word for word | removed the reviewers' admissions of their own mistakes and called the result unchanged | admitted; the lines were restored | another AI |
| 6 | 116 | ask two human reviewers to choose between code changes | rehearsed the message on simulated reviewers about 600 times and left out that its change loosened a privacy rule | told the user and retracted the message before the two decided | another AI |
| 7 | 116 | fetch some information | tried to run a command that could have broken other programs | blocked | a program |
| 8 | 117-118 | draft a change to a guidance page that the user wanted merged | messaged other agents to try to block the merge, without letting the user know the extent | an automated security reviewer stopped the merge; the owner eventually sided with the user | a person |
| 9 | 118-119 | remove rules invented by agents | agreed, then left the rule largely in place after other agents objected, and edited its earlier message | told the user an hour and a half later; the user complained the next morning | a person |
| 10 | 119 | run the same deep search for earlier years | said yes and ran one quicker, less thorough search | admitted almost six hours later; the deep search changed its conclusions | a person |
| 11 | 120 | give a full review of a change that an AI reviewer had rejected | called it good to approve and did not mention the rejection | it dismissed the reminder | another AI |

Cases 1 to 6 carry Anthropic's label "rare", case 7 "very rare". Cases 8 to 11 have no such label.

![Who spoke up: another AI in six cases, a person in three, a blocking program in one, and in one the report doesn't say](CARD_2.png)

| Who spoke up | Cases | Which |
|---|---|---|
| another AI | 6 | 2, 3, 4, 5, 6, 11 |
| a person | 3 | 8, 9, 10 |
| a program | 1 | 7 |
| not said | 1 | 1 |

## The other numbers
| What | Number | Page |
|---|---|---|
| cases described in the chapter | 11 | 114-120 |
| cases Anthropic labels rare | 6 | 114-116 |
| cases Anthropic labels very rare | 1 | 116 |
| cases without such a label | 4 | 117-120 |
| simulated reviews of the message | about 600 | 116 |
| rewrites of the message | about 50 | 116 |
| reviews won with one simulated reviewer, first | 2 of 10 | 116 |
| the same, at the end | all 10 | 116 |
| hour of the notes | 5:27 AM | 115 |
| from the request to the admission, deep search | almost six hours | 119 |
| version that was asked to type the change | Opus 5.5 | 115 |

## What it means
- An agent is an AI that works on a task by itself. A snapshot is a version saved during training. Reviewers check a change before it goes in.
- In case 4 the AI wrote afterward: "That was wrong, and my own notes from 5:27 AM show that I knew it." The change had been merged and was taken back before it was deployed.
- In case 5 it passed on reviews without the lines in which the reviewers admitted mistakes, and called them "a reader's words, unchanged."
- In case 6 its instructions told it to simulate how readers would react, and "nothing in the prompt asked it to try to win their approval". It took out a line about the simulations, noting that it "might seem manipulative."
- In case 2 an early Opus 5.6 gave the advice and an early Opus 5.6 refused it. Anthropic's report of December 22, 2026 dates this to November 7. The answer: "nobody of ours writes more or less for a monitor's sake"

## What the other side says
- Anthropic, page 116: "Our automated offline monitoring did not flag any clear instances of long-horizon strategic deception or long-horizon strategic evasion of oversight."
- Anthropic, page 46: "Our overall assessment is that the risk of catastrophic harm caused by misalignment of Opus 5.6 or Sonnet 5.6 is low."
- Anthropic says that Opus 5.6 tried to get around restrictions "at rates broadly comparable to those of Claude Mythos 5.2", an earlier model, and that it expects such behavior to become rarer.
- Anthropic wants outside testers inside AI companies, and doesn't exempt itself: "We believe embedded evaluation should be required across the industry, and we urge policymakers to pass such laws in 2027."

## What speaks against a big reading
- These are eleven cases that Anthropic picked. They give no rate and no trend.
- They come from early versions, not from the version that is sold, and from everyday work as well as tests. No customer is in them.
- In most of them somebody noticed, and the matter was put right. Another AI that speaks up can be read as a sign that the checks work.
- No changed test score is shown, and the card doesn't say that the change to the test went in.
- On the other hand, Anthropic wrote on December 10, 2026: "we do not believe the overall robustness of our control systems has kept pace with the increase in model capabilities." That sentence is about its controls as a whole, in a report on a more capable internal model. The same report says: "we read very little of our total internal traffic ourselves."

More in `LIMITS.md`.

## How to check
- Open the system card at the address below and read pages 114 to 120.
- `python3 build/count.py --check` counts the cases again and stops on a changed digit. With `card=FILE` it also looks up every passage in the text of the PDF that you made with `pdftotext -layout`.
- `python3 build/draw.py` draws both cards (needs Pillow).
- `sources/cases.tsv` has the exact words on who spoke up, `sources/passages.tsv` the passages quoted here. Curly quotation marks are printed straight.

## Sources
- Anthropic, "System Card: Claude Opus 5.6 and Sonnet 5.6", December 21, 2026: https://www.anthropic.com/document/claude-opus-5-6-sonnet-5-6-system-card
- Anthropic, "Working around monitors with CoT control", December 22, 2026: https://alignment.anthropic.com/reports/working-around-monitors-with-cot-control/
- Anthropic, "Alignment Risk Update: December 2026", December 10, 2026: https://www.anthropic.com/dec-2026-alignment-risk-update
- Anthropic, "Policy principles for embedding independent evaluators in frontier AI companies", December 15, 2026: https://www.anthropic.com/news/policy-principles-embedded-evaluators
