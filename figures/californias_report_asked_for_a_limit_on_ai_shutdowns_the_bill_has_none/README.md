# California’s own report asked for a limit. The bill has none.

![Six printed lines from page 10 of the report, with the sentence on open models marked yellow, and under them SB 13’s sentence on the emergency shutdown.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

An open model is an AI whose file, the model weights, anybody can download and run. The report calls such models "open-weight."

On November 16, 2026 a report to California’s governor said that the maker of an open model can’t shut down the copies that others run, and asked for shutdown rules only where the maker has control. On December 7, three weeks later, the bill SB 13 asked for an emergency shutdown. That limit isn’t in its text.

## The report, November 16, 2026

["AI Safety in 2026 and Beyond"](https://www.govops.ca.gov/wp-content/uploads/sites/11/2026/11/FINAL_-AI-Safety-in-2026-and-Beyond-v2.pdf), by its cover "A Report to the Governor from the California Government Operations Agency."

| Page | Words |
| --- | --- |
| 10 | "These models also require safety and security testing, but some requirements, such as an emergency shutdown, should not be imposed where they are impracticable. **An open model developer cannot deliver an emergency shutdown for a model that others host and deploy.**" |
| 9 | "**For open-weight developers, requirements should only apply to model deployments within their control.**" This closes the paragraph on the shutdown plan. |
| 78 | "The decision to openly release model weights presents further challenges, as developers generally cannot recall or shut down independently operated copies of models once their weights have been released publicly. However, third parties that do have access to such models may have a responsibility to act, and the state should update such requirements as conditions evolve." |
| 25 | "The state should consider targeted changes where the standard requirements would degrade the state’s open-weight ecosystem without corresponding benefit." The emergency shutdown is its example. |

**Who wrote it, by the report itself.** Page 5: "the California Government Operations Agency, in consultation with the California Office of Emergency Services and outside AI experts, has developed recommendations for legislative action." Page 84: "The California Government Operations Agency is grateful for the contributions of the four leading AI experts who advised on the development of this report." The same page: "The conclusions and recommendations in this report should not be assumed to reflect the views of these individuals or the institutions with which they are affiliated." So this is the agency’s report, with advice from experts.

**What the governor had asked for.** Page 5: "The executive order asked for recommendations in four areas: (1) standards, (2) independent verification organizations, (3) critical safety incident reporting, and (4) emergency shutdown requirements."

## The bill, December 7, 2026

[SB 13, the AI Safety Act](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202720280SB13), by State Senator Jerry McNerney, as introduced.

- The duty, section 8898.11(a) on the risk containment protocol: "A frontier developer shall create and maintain a risk containment protocol that enables it to shut down and contain its frontier models in an emergency, including any frontier model or other artificial intelligence system involved in recursive self-improvement."
- The test, subdivision (c): "An IVO shall test and verify the risk containment protocol on an ongoing basis to confirm that the frontier developer can carry out an emergency shutdown". An IVO is an independent verification organization, an inspector that the state designates.
- The one place that names open models, section 8898.9(c)(2), on what the inspector evaluates: "Model development, including an evaluation of open-weight models and an assessment of whether safeguards remain effective when models are modified."
- Emergency plans, section 8898.9(c)(5): "Emergency plans, including testing of the frontier developer’s risk containment protocols and whether systems can be stopped if normal controls fail."

The words "copy," "copies," "third party" and "the developer’s control" don’t stand in the bill. The bill has two sections with the number 8898.11. The duty is in the second.

## The other bill of the same day

[AB 1](https://leginfo.legislature.ca.gov/faces/billTextClient.xhtml?bill_id=202720280AB1), by Assembly Member Bauer-Kahan, asks for a plan like this one, too. Its section 22757.12.3(a)(2) says what the developer must be able to do: "Suspend the research, development, assessment, use, and release of frontier models under the frontier developer’s control." Section 22757.11(w) says what that means: "“Under the developer’s control” means researched, developed, assessed, stored, or used through systems or services maintained by, or on behalf of, a frontier developer or its affiliates."

| | Asks for an emergency stop | Limits it to what the maker controls |
| --- | :---: | :---: |
| The report, November 16 | yes | yes, for open models |
| AB 1, December 7 | yes | yes |
| SB 13, December 7 | yes | not in the text |

[Every quotation with its place and address](tables/the_words.tsv) · [the table](tables/the_comparison.tsv)

## What speaks against a big reading

1. **SB 13 doesn’t say that copies count.** It says "its frontier models." A reader can take that as the models that the developer runs. The bill leaves the question open, and it orders no recall of downloaded copies.
2. **A state agency would fill in the details.** Section 8898.13: "The agency shall adopt regulations necessary to accomplish the purposes of this chapter." It is the Government Operations Agency, the one that wrote the report. Its rules might add the limit.
3. **The report wants an emergency shutdown, too.** Page 8: "Every large frontier developer must create a Risk Containment Protocol (RCP), tested and verified on an ongoing basis by an IVO, to show they are capable of shutting down models in case of emergency." On this point SB 13 does what the report asks.
4. **The report doesn’t want open models left alone.** It wants them tested and audited like closed ones, and says that others who hold such a model may have a responsibility to act.
5. **Only the most powerful models are meant,** the "frontier models" of the state’s existing AI law.
6. **The maker of an open model can do a part of it:** stop its own service and its own downloads.
7. **No document here says why the limit isn’t in SB 13,** or that anybody left it out on purpose.
8. **It is a first draft.** The fine is still a blank ("$____"), and [the legislature’s record](https://downloads.leginfo.legislature.ca.gov/pubinfo_2027.zip) says that the bill may be acted upon on or after January 7, 2027. It can be amended at any step.

## How to check it

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

To draw the card and its two previews again, into this folder or into another one:

```sh
python3 -IB build/draw_card.py --write
python3 -IB build/draw_card.py --write FOLDER
```

The report’s lines on the card are a cut from its PDF, saved as [report_page10.png](build/report_page10.png). To cut them again (this needs `pdftoppm` from Poppler):

```sh
python3 -IB build/draw_card.py --cut REPORT.pdf
```

Both programs need Python 3.11 or later and [Pillow](build/requirements.txt). The check draws the card again and compares every pixel. With `--papers FOLDER`, a folder with the documents of [the source list](sources.tsv), `count.py` finds every quotation on its page and counts the words in the bill again. Success ends with `count: PASS`.

Another version of the card: [CARD_v2.png](CARD_v2.png), [in words](ALT_v2.txt), drawn by [draw_card_v2.py](build/draw_card_v2.py).
