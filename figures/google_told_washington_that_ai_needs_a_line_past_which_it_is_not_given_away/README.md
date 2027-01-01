# Google wanted a line: past it, AI isn't given away.

![Google's sentence in the print of its own letter, page 17, with the words "thresholds beyond which the model weights should not be openly shared" marked yellow. Under it two bars: of 239 comments from people writing for themselves, 165 wanted open models kept open and 19 wanted a binding limit on them.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

An open model is an AI whose file, the model weights, anybody can download and run. A closed model stays on the company's computers, and people rent it.

In February 2024 the Commerce Department asked the public about open models, docket NTIA-2023-0009. Google, OpenAI and Anthropic each sent a letter on March 27, 2024. All three sold closed models.

## The sentence and what stands around it

[Google's letter](https://www.regulations.gov/comment/NTIA-2023-0009-0255), page 17, in the answer to the department's question 8, on how to plan today for open models of the future:

> We need more consensus in the AI community regarding a number of important questions. Governments have an important role to play in convening and supporting these discussions and in facilitating ongoing public-private collaboration and research. **Labs and relevant domain experts should consult with governments to establish thresholds on the potential risks of open models, in order to inform release decisions—including thresholds beyond which the model weights should not be openly shared.**

The next paragraphs say that this needs better tests of models first, and that "The US government has a crucial role in defining acceptable thresholds in specific domains, particularly in high-consequence domains like those related to CBRN threats." CBRN stands for chemical, biological, radiological and nuclear.

## Three more passages in the same direction

| Page | Google's words |
| --- | --- |
| 10 | "By extension, we believe there is a class of future models whose capability profile should lead to a strong presumption against making their weights openly available." |
| 3 | "Potential procedural guidelines could suggest that developers who are considering the release of weights for their most capable models would first need to deploy those models via more controlled modalities—such as APIs—for an extended period of time without major safety incidents." |
| 3 | On risk thresholds and red lines: "These should be developed in coordination with governments and civil society—not by labs alone." |

An API is the door through which customers use a model that stays with the company.

## What OpenAI and Anthropic wrote

Neither letter has a sentence like Google's on a line for open models.

**[OpenAI](https://www.regulations.gov/comment/NTIA-2023-0009-0211), page 4:** "In the case of highly-capable foundation models which require significant resources to create (on the order of hundreds of millions of dollars or more), we believe that AI developers should assess their model’s potential to pose catastrophic risks, and, if the model’s risk level is found to be high, put appropriate mitigations in place before deploying or releasing it." Then: "Such assessments make sense regardless of whether the model’s weights are intended to be released widely or through an API." Page 2: "we believe the best American AI ecosystem will include both."

**[Anthropic](https://www.regulations.gov/comment/NTIA-2023-0009-0233), page 2:** "our comment recommends that powerful general purpose AI models—those that are open source and proprietary—undergo standardized safety testing." Page 4: "It is critical to drive transparency and trust in AI technology while ensuring appropriate safety thresholds are met before release." Page 2 also has: "Our core belief is that while the vast majority of today’s AI models are safe to release openly, that may not always be true in the future." And: "constraining the open dissemination of AI research and AI systems could have a chilling effect on competition in AI markets and personal liberties, which should be viewed as an extreme cost."

[Every quotation with its page](tables/the_words.tsv).

## Who asked for what

The docket holds 334 comments. Seven came twice and count once.

| Who | Comments | Keep them open | A binding limit | Wait, or be ready | No clear side |
| --- | ---: | ---: | ---: | ---: | ---: |
| People | 239 | **165** | **19** | 6 | 49 |
| Companies | 42 | 19 | 4 | 7 | 12 |
| Groups and research centers | 43 | 13 | 11 | 2 | 17 |
| Experts in their own names | 2 | 1 | 0 | 1 | 0 |
| A government | 1 | 0 | 0 | 1 | 0 |

Google and OpenAI are among the seven companies under "wait, or be ready". Anthropic is one of the four under "a binding limit", for its safety tests. Trade associations count as companies. [Every comment with its answer, the sentence that decides and its address](tables/the_334_comments.tsv).

## What speaks against a big reading

1. **Google warned against early limits in the same letter.** Page 17, footnote 57: "The Commerce Department should be cautious about imposing restrictions on the release of models before the government, civil society, and industry develop more precise definitions on which to base those decisions." It goes on: "Overly restricting the release of the models based on limited factors, such as compute power rather than capabilities, could limit the innovations and benefits we have seen countless times from making technology available openly."
2. **Google gives models away.** Page 1: "We are one of only a handful of companies to have released both state-of-the-art closed artificial intelligence (AI) models (such as Gemini) and models with open weights (including our lightweight Gemma family), and we are pleased to share our learnings and perspective."
3. **Google liked most open models of the day.** Page 3: "Although there are signs of misuse in some current open models, we believe that, on balance, the benefits of many open models still significantly outweigh the risks."
4. **The sentence asks for no ban.** Labs and experts "should consult with governments", and the thresholds are there "to inform release decisions". The letter doesn't say who would enforce the line. It puts no number on it.
5. **The line is about risk,** and the letter names weapons and hacking as examples. That a company with closed models would gain from it is a conclusion of readers. The letter doesn't say it.
6. **The letter is from March 2024.** It shows what Google said then.
7. **Our own table doesn't put Google under "a binding limit".** It stands under "wait, or be ready", because of the warning in footnote 57.
8. **Google wasn't alone.** Nineteen comments from people, eleven groups and four companies went further and wanted a binding limit.

## How to draw the card again

```sh
python3 -IB build/draw_card.py --write
```

It writes `CARD.png` and the two previews from the words in the program, the two fonts in `build/fonts` and [four lines of page 17 as they stand in the letter](build/google_page_17.png). The program cuts these lines between the words and sets the pieces in shorter lines. Each letter is the letter's own print, the line breaks are ours. With the PDF of the letter and the program pdftoppm it cuts the four lines out again:

```sh
python3 -IB build/draw_card.py --cut N0255.pdf --write
```

[What the card leaves out](LIMITS.md).

## How to check it

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

It needs Python 3.11 or later and [Pillow](build/requirements.txt), counts the comments again, finds each quotation of this page in the table and draws the card again. With `--papers FOLDER` and the program pdftotext it also finds every quotation on its page in the three letters. Success ends with `count: PASS`. [Addresses, dates and file hashes](sources.tsv).

Another version of the card: [the line as a drawing](CARD_v2.png), [in words](ALT_v2.txt), [its program](build/draw_card_v2.py). Its circles are our drawing and measure nothing.
