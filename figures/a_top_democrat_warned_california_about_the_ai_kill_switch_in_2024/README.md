# A top Democrat warned California about AI kill switches. Now they’re back.

![Nine printed lines from page 2 of Rep. Zoe Lofgren's letter of August 7, 2024. One sentence is marked yellow: that no entrepreneur would want to build a product around an AI system if the developer could pull the plug at any time. Under them, smaller, a line of California's new bill SB 13, with the words on shutting down and containing marked.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

In 2024 a bill in California, SB 1047 by State Senator Scott Wiener, asked the makers of the biggest AI models to build in a "full shutdown." On August 7, 2024 Rep. Zoe Lofgren wrote Wiener [a letter of three pages](https://lofgren.house.gov/sites/evo-subsites/lofgren.house.gov/files/evo-media-document/8.7.24%20to%20Senator%20Wiener.pdf). On December 7, 2026 State Senator Jerry McNerney brought in [SB 13](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202720280SB13), which asks for a plan for an emergency shutdown. All three are Democrats.

Open-source AI is the kind whose file anybody can download and run.

## The letter

Lofgren signed as Ranking Member, the leader of the minority, of the House Committee on Science, Space, and Technology. The district takes in part of Santa Clara County, which by [Lofgren's own page](https://lofgren.house.gov/about/our-district) "is often referred to as 'Silicon Valley'".

**On open-source AI,** page 2: "This bill would reduce this practice by holding the original developer of a model liable for a party misusing their technology downstream. The natural response from developers will be to stop releasing open-source models." The practice is that bigger companies make their models available to smaller ones.

**On the shutdown,** the next sentences: "Further, the bill would require developers to add kill switches to their AI systems, which would allow them to turn off the AI system at any time. Kill switches, while they sound good in theory, would decimate the ecosystems that spring up around AI models. No entrepreneur would want to build a product around an AI system if the developer could pull the plug at any time."

**The advice,** page 3: "I strongly urge the legislature to put this bill aside for further study and consideration."

## The new bill

[SB 13](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202720280SB13), as introduced: "A frontier developer shall create and maintain a risk containment protocol that enables it to shut down and contain its frontier models in an emergency". An outside checker "shall test and verify the risk containment protocol on an ongoing basis to confirm that the frontier developer can carry out an emergency shutdown". A frontier model is one "trained using a quantity of computing power greater than 10^26 integer or floating-point operations", by [the law of 2025](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202520260SB53) that SB 13 points to.

McNerney was in Congress before, and by [the Senate's biography](https://sd05.senate.ca.gov/biography) a member of the Committee on Science, Space and Technology.

## Which copies does the shutdown mean?

| Day | Version | Copies |
| --- | --- | --- |
| February 7, 2024 | SB 1047, as introduced | copies in the control of a person |
| June 5, 2024 | SB 1047, amended | copies in the control of the developer or of a computing center |
| July 3, 2024 | SB 1047, the version when Lofgren wrote | copies only if the developer controls them; no such limit on the model itself |
| August 7, 2024 | Lofgren's letter | |
| August 19, 2024 | SB 1047, amended | the model and its copies only if the developer controls them |
| August 22, 2024 | SB 1047, the last change | the same |
| September 3, 2024 | SB 1047, as sent to the governor | the same |
| September 29, 2024 | [Vetoed by the governor](https://leginfo.legislature.ca.gov/faces/billHistoryClient.xhtml?bill_id=202320240SB1047) | |
| December 7, 2026 | SB 13, as introduced | it does not say |

[The words of each version with its address](tables/the_shutdown_in_seven_versions.tsv). The bill was also amended on other days in the spring and on June 20, 2024. In the version of July 3 a "covered model derivative" includes "An unmodified copy of a covered model."

[Every quotation with its address](tables/the_words.tsv).

## What speaks against a big reading

1. **The bill of 2024 had already left out copies that the developer didn't control.** That stood in the version of July 3, five weeks before the letter. So the kill switch in that version didn't reach a copy on somebody else's computer.
2. **The letter is about SB 1047.** It says nothing about SB 13, which came more than two years later.
3. **The sentence on open-source models and the one on entrepreneurs have two different reasons.** That developers would stop releasing open-source models follows in the letter from liability for misuse. The sentence on entrepreneurs is about kill switches in AI systems of every kind, closed ones too.
4. **Liability is Lofgren's reading.** The version of July 3 let the Attorney General sue over violations of the bill's own duties. One of the duties was not to release a model if there is an unreasonable risk that it can cause or enable a critical harm.
5. **Lofgren left a door open.** "Maybe it is the case that the risks posed by open sourcing models with potentially dangerous capabilities justify this precaution. But current evidence suggests otherwise." That was the evidence of August 2024.
6. **Lofgren isn't against rules for AI.** "I firmly support AI governance to guard against demonstrable risks to public safety", page 1, and on page 3: "I support some provisions of the bill, like CalCompute research and the whistleblower protection provisions."
7. **The bill was narrowed after the letter.** From August 19, 2024 the shutdown was limited to a model "controlled by a developer," and by August 22 the planned Frontier Model Division was gone from the bill. That this came after the letter doesn't show that it came because of the letter.
8. **Nobody could see if the forecast was right,** because the governor vetoed the bill.
9. **SB 13 can be read narrowly.** It speaks of the developer's plan and "its frontier models," for emergencies. It asks for a plan and a test of the plan, and a state agency would write the regulations. Whoever reads "its" as "under its control" gets the limit of 2024.
10. **SB 13 has open models in view.** The outside checker's evaluation includes "an evaluation of open-weight models and an assessment of whether safeguards remain effective when models are modified." The bill doesn't forbid them.
11. **SB 13 is a first draft.** The amount of the fine is still a blank.

## How to check it

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

It needs Python 3.11 or later and [Pillow](build/requirements.txt), finds each quotation of this page in the tables, draws the card again and compares every pixel. With `--papers FOLDER` it finds every quotation in its document, too. Success ends with `count: PASS`. [Addresses, dates and file hashes](sources.tsv).

## How to draw the card again

```sh
python3 -IB build/draw_card.py --write
```

It writes the card and both previews. [The passage of the letter](build/crops/letter_page2.png) is a cut-out from page 2 of the PDF, nine whole lines at 432 dots an inch; only the yellow is ours. The PDF names the typeface Times New Roman without bringing it along, so every computer shows its own closest one. The words of SB 13 come from [the table of quotations](tables/the_words.tsv) and are set in our type, with our line breaks, from the fonts in `build/fonts`. The three dots at their end stand for the rest of the sentence, which takes in AI systems that work on improving AI.

Another version of the card: [an arch with its keystone pulled out](CARD_v2.png), [in words](ALT_v2.txt), [its program](build/draw_card_v2.py).
