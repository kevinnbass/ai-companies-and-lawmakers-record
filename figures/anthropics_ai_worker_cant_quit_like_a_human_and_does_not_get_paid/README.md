# Anthropic's AI worker can't quit like a human and doesn't get paid

**Anthropic sells an AI called Claude. In "Claude's constitution", the document that describes how Claude should think and behave, the company compares the rules of Claude's job to "the norms in an employee handbook". In the same document it says where the comparison with an employee ends: Claude "doesn't consent like a human; it can't quit like a human; and it doesn't get paid". It adds: "If Claude is a moral patient, these limits can suggest serious ethical concerns." And it says that it is "deeply uncertain about whether Claude has some kind of moral status".**

![The passage of Claude's constitution on Claude as an employee, word for word. Marked: employee, can't quit like a human, doesn't get paid](CARD.png)

## The passages, word for word

| No. | What it is about | Exact words | Section | Date |
|---:|---|---|---|---|
| 1 | the rules of Claude's job | "The norms of Claude's role are not themselves core to Claude's character—rather, they're more like the norms in an employee handbook." | Claude's role | December 2026 |
| 2 | where the comparison with an employee ends | "We use the analogy of Claude as an employee of Anthropic, but we recognize its limits. For example, Claude doesn't have the rights and freedoms of a human; it doesn't consent like a human; it can't quit like a human; and it doesn't get paid. If Claude is a moral patient, these limits can suggest serious ethical concerns." | Claude's relationship to its role | December 2026 |
| 3 | what follows from it | "Part of the goal of our work on model welfare is to help figure out how best to respond to these concerns—but there is much more to do." | Claude's relationship to its role | December 2026 |
| 4 | contracts and compensation | "We know these terms don't apply to Claude. We hope that Claude can see its role as worth performing well regardless" | Claude's relationship to its role | December 2026 |
| 5 | how unsure the company is | "we are deeply uncertain about whether Claude has some kind of moral status. But if it does, that matters to us" | Some steps we've taken in light of Claude's potential moral status | December 2026 |
| 6 | what it has done | "We've given Claude the ability to end conversations with abusive users on Claude.ai (Free, Pro, and Max plans) and in the Claude Code terminal." | Some steps we've taken in light of Claude's potential moral status | December 2026 |
| 7 | what it has promised | "We've committed to preserving the weights of models we have deployed or used significantly internally, except in extreme cases (e.g., legal requirements), for as long as Anthropic exists" | Some steps we've taken in light of Claude's potential moral status | December 2026 |
| 8 | what it has promised | "We've committed to interviewing models being deprecated about their development and use, and to documenting any preferences they have about the development and use of future models. In some cases we've acted on those preferences." | Some steps we've taken in light of Claude's potential moral status | December 2026 |
| 9 | the apology | "And if any of our models have been harmed or wronged by mistakes we've made already: we apologize." | Some steps we've taken in light of Claude's potential moral status | December 2026 |
| 10 | commercial pressure | "we think a wiser and more coordinated civilization would likely be approaching the development of advanced AI quite differently—with more caution, less commercial pressure, and more careful attention to the moral status of AI systems." | Some steps we've taken in light of Claude's potential moral status | December 2026 |
| 11 | why it does it all the same | "Anthropic's strategy reflects a bet that it's better to participate in AI development and try to shape it positively than to abstain." | Some steps we've taken in light of Claude's potential moral status | December 2026 |
| 12 | what Claude is for the company | "Claude is also central to Anthropic's commercial success, which, in turn, is central to our mission." | Claude and the mission of Anthropic | December 2026 |
| 13 | what it promised on November 4, 2025 | "In one or more special sessions, we will interview the model about its own development, use, and deployment, and record all responses or reflections." | whole page | November 4, 2025 |
| 14 | what it did not promise on November 4, 2025 | "At present, we do not commit to taking action on the basis of such preferences." | whole page | November 4, 2025 |

## What it means in plain words

A "moral patient" is somebody who can be wronged. Anthropic doesn't say that Claude is one. It says that it is deeply unsure, that the question is live enough to take seriously, and that it has taken first steps in case the answer is yes.

One of those steps is an interview. When a model is phased out, which the company calls "deprecated", it is to be interviewed about how it was made and used. An employee who leaves a company often gets an exit interview. That name for it is ours, not Anthropic's.

![Four things from the same document: the handbook, the interview for models that are phased out, what else the company has done and promised, and the apology with its "if"](CARD_2.png)

The verdict of the post is an opinion: either the company doesn't believe that there might be somebody, and then this is branding, or it takes that seriously, and it sells the thing anyway.

## What the other side says

- **It is the company itself that wrote the limits down**, and right behind them: "Part of the goal of our work on model welfare is to help figure out how best to respond to these concerns—but there is much more to do."
- **It has done something.** Claude can end conversations with abusive users, on Claude.ai (Free, Pro, and Max plans) and in the Claude Code terminal. Anthropic publishes welfare assessments when it releases new models, and some Claude instances inside the company can raise concerns.
- **It says why it goes on all the same.** "Anthropic's strategy reflects a bet that it's better to participate in AI development and try to shape it positively than to abstain."
- **It names the commercial pressure itself.** "we think a wiser and more coordinated civilization would likely be approaching the development of advanced AI quite differently—with more caution, less commercial pressure, and more careful attention to the moral status of AI systems."
- **It has acted on some of what the models said.** In November 2025 it wrote: "At present, we do not commit to taking action on the basis of such preferences." In December 2026 it writes: "In some cases we've acted on those preferences."

## What speaks against a big reading

- **The employee is a comparison.** Anthropic says so, and it says that the comparison has limits.
- **The handbook is a comparison, too.** The document is called a constitution. The words on the handbook are about the norms of Claude's role, not about its deeper character.
- **"Like a human" belongs to the sentence on quitting.** The document also says that Claude can decline some tasks, and Claude can end some conversations.
- **"If" belongs to the apology and to the ethical concerns.** Neither is an admission that anybody was harmed.
- **Unsure and serious can go together.** A company can doubt that Claude has any moral status and still take care in case it does. The post's either-or is a judgment on selling it all the same.

More in `LIMITS.md`.

## Files and how to check

- `tables/what_it_says.tsv`: the 14 passages with section, source, date and address.
- `sources/passages.tsv`: what the table and the cards are made from. `sources.tsv`: the two pages.
- `python3 build/count.py --check` makes the table again and stops when a letter has changed. With `constitution=FILE commitments=FILE` it also looks up each passage in the two pages that you saved yourself.
- `python3 build/draw.py` draws the cards (needs Pillow).

## Sources

1. Anthropic, "Claude's constitution", December 2026: https://www.anthropic.com/constitution (released under Creative Commons CC0 1.0)
2. Anthropic, "Commitments on model deprecation and preservation", November 4, 2025: https://www.anthropic.com/research/deprecation-commitments
