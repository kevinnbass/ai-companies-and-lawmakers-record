# Eight AI bills are harder on AI that you download

![A list of the eight bills. Each row has the number of the bill, its sponsor with the party, and a few words of one rule, the key words marked yellow.](CARD.png)

**A second card, one point only:**

![Eight AI bills are harder on AI that you download](CARD__v2.png)

[That card in words](ALT__v2.txt). Draw it again: `python build/bigcard.py build/card_v2.json CARD__v2.png`.

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

Open-source AI, also called an open model, is AI whose file, the model weights, anybody can download and run. Other AI stays on the company's servers, and people rent it.

Eight different AI bills of this Congress have at least one rule that is harder on AI that people download than on AI that they rent. None of the eight is a ban on open-source AI. None is law, and all of them end with this Congress on January 3, 2027.

## The eight bills, one rule each

| Bill | Who, when | Section | Its words | The company that rents out its AI | The maker whose AI was downloaded |
| --- | --- | --- | --- | --- | --- |
| [S. 5471](https://www.govinfo.gov/content/pkg/BILLS-119s5471is/xml/BILLS-119s5471is.xml), AI Systems Transparency Act | Sen. Coons (D), September 23, 2026 | 4(c)(2)(B)(ii)(II) | "how often the model refuses a prohibited prompt" | Counts it in the records of its own service. | Has no record of what people ask on their own computers. It needs reports of others, samples or tests. |
| [H.R. 9619](https://www.govinfo.gov/content/pkg/BILLS-119hr9619ih/xml/BILLS-119hr9619ih.xml), People-First Chatbot Act | Rep. Foushee (D), July 9, 2026 | 2(c)(1) | "assess the artificial intelligence chatbot for the risk of any covered harm, emotional dependence, or compulsive usage" | Can see how its users talk to the chatbot, and how long. | Does not see the talks that run on other people's computers. |
| [S. 6004](https://www.govinfo.gov/content/pkg/BILLS-119s6004is/xml/BILLS-119s6004is.xml), Independent Artificial Intelligence Examiner Act | Sen. Kelly (D), December 16, 2026 | 8(e)(5) | "submit and carry out a plan under paragraph (2) of subsection (b) to remediate the risk that was the basis for the directive" | Changes the model on its own servers, once for everybody. | Can publish a fix. The copies that are out change only if their owners install it. |
| [H.R. 11453](https://www.govinfo.gov/content/pkg/BILLS-119hr11453ih/xml/BILLS-119hr11453ih.xml), AI Safety Commission Act | Rep. Menendez (D), December 15, 2026 | 204(c)(1)(B) | "monitor relevant capabilities, misuse, and incidents, and safeguard performance" | Sees misuse in its own service and can act on it. | Learns of misuse from others, and people can remove the safeguards of their copy. |
| [S. 5856](https://www.govinfo.gov/content/pkg/BILLS-119s5856is/xml/BILLS-119s5856is.xml), MONITOR Act | Sen. Schiff (D), December 3, 2026 | 5(f) | "including each threshold, mitigation, notification point, and pause condition stated in the frontier artificial intelligence safety compliance plan" | Can pause its service for everybody. | Can stop its own downloads. The copies that are out keep running. |
| [H.R. 9925](https://www.govinfo.gov/content/pkg/BILLS-119hr9925ih/xml/BILLS-119hr9925ih.xml), FRONTIER Act | Rep. Obernolte (R), July 23, 2026 | 5(b) | "ongoing assessment of the adequacy of the very large frontier developer’s frontier AI framework, governance policies and practices, risk-monitoring, and mitigation of detected risks" | Can show its records and repair what the outside checker finds. | Has less to show on copies that others run, and a repair does not reach them by itself. |
| [S. 2937](https://www.govinfo.gov/content/pkg/BILLS-119s2937is/xml/BILLS-119s2937is.xml), AI LEAD Act | Sen. Durbin (D), September 29, 2025 | 3(11)(A)(i), for 101(d)(2) | "was not authorized or reasonably anticipated by the developer when the covered product left the control of the developer" | Decides itself what customers can change. | Lets everybody change the AI. Such changes are expected, so the way out for unexpected changes is narrower. |
| [S. 5493](https://www.govinfo.gov/content/pkg/BILLS-119s5493is/xml/BILLS-119s5493is.xml), Ban Artificial Superintelligence Act of 2026 | Sen. Sanders (I), September 23, 2026 | 9(b) | "that may be foreseeably modified to produce artificial superintelligence or superintelligence precursor characteristics" | Keeps the model file, so outsiders cannot change it. | Has to think of every change that anybody could make to the file. |

S. 5493 has the same text in the House, [H.R. 10538](https://www.govinfo.gov/content/pkg/BILLS-119hr10538ih/xml/BILLS-119hr10538ih.xml), by Rep. Casar, September 24, 2026. The two count as one bill.

[The whole table with sponsors, status and addresses](tables/the_bills.tsv)

## Why a download makes the difference

[The UK's AI Security Institute, July 17, 2026](https://www.aisi.gov.uk/blog/how-far-behind-the-frontier-are-leading-open-weight-models-on-cyber): "The same openness underpinning these benefits precludes many of the safety measures that closed model developers can use to detect and disrupt misuse, iterate on safeguards as vulnerabilities emerge, control user access and withdraw models. Once open weight models are released, these options are lost permanently: safeguards can be removed, and copies can be downloaded, redistributed, and run on private systems beyond monitoring."

## Whom each bill covers, what it says for open models, and the other reading

| Bill | Who is covered | What it says for open models | The other reading |
| --- | --- | --- | --- |
| S. 5471 | Makers of generative AI used in systems with at least 1,000,000 monthly users in the United States together (100,000 where minors may have accounts), or named by the Federal Trade Commission. | It covers open models by name: "including an open weight model or an open source model" (section 2(7)). It has no exception for them on this point. | It asks for "an overview", not for a log of every question. The Federal Trade Commission writes the details, and an overview from tests or hosts may be enough. |
| H.R. 9619 | Whoever creates, distributes or makes public a chatbot, with no minimum size. | Nothing. | A bare model file is no "chatbot" (section 5(3) and 5(14)), so it would be outside. The chatbot is assessed, not each user, and the Federal Trade Commission sets the metrics. |
| S. 6004 | Makers of models trained with more than 10^26 operations, or that meet criteria set by rule. | It asks for no license (section 15(1)). That helps both kinds. Open models are not named. | The rule starts only after a halt that the Secretary of Commerce orders or confirms. The bill does not say that the plan must reach copies of others. |
| H.R. 11453 | Makers of "systemic-risk systems", which a new commission would name. Lighter duties for everybody else. | "The Commission shall not issue a categorical ban of open-weight models under this section." (section 204(c)(3)) | A developer is responsible for duties "within its control" (section 304(a)). Outside reports and own tests may be enough. |
| S. 5856 | Makers of models trained with 10^26 operations or more, for this rule. | Nothing. "Deploy" includes making the model weights available (section 2(11)). | The company writes the plan itself and can promise only what it controls. Stopping its own supply may count as a pause, because "deploy" means making available. |
| H.R. 9925 | For this rule only makers with more than $5 billion in revenue and at least $10 billion in AI spending within 36 months. | Nothing. It counts "releasing a model weight" among the changes that can call for a new risk report (section 2(20)). | The checker judges plans and actions that the company "has taken or intends to take" (section 5(g)), not success on every copy. Very few companies are this large. |
| S. 2937 | Makers of any AI system, with no minimum size. | Nothing. | It is a rule on who pays for harm, not a task. The injured person must prove a defect at the time of release, and one rule holds for both kinds. |
| S. 5493 | Any person. The rule quoted here has no minimum size. | Nothing. | The ban is on a kind of system. It counts use inside the company, too, so it can hit a rented AI just as hard. The bill also stops new training of the biggest models of both kinds for a time. |

## How the eight were found

Two readers went through the bills separately. The second didn't see the first one's answers. For each rule they asked: same maker, same AI, is this rule harder to keep if people download it than if they rent it? "Harder" means that the maker loses a way to see, repair or control something, or gets an extra task or risk. A bill counts only where both readers found such a rule. For this page all eight bills were read again, and for each one rule was picked that both readers had marked as harder.

## What speaks against a big reading

1. **Other bills protect open models.** [S. 5953](https://www.govinfo.gov/content/pkg/BILLS-119s5953is/xml/BILLS-119s5953is.xml), section 10(3), gives the government no power to "regulate the development, release, distribution, modification, or use of open-weight models". [S. 5896](https://www.govinfo.gov/content/pkg/BILLS-119s5896is/xml/BILLS-119s5896is.xml) and [H.R. 10152](https://www.govinfo.gov/content/pkg/BILLS-119hr10152ih/xml/BILLS-119hr10152ih.xml) want to "support the adoption and use of qualified open models". One of the eight, H.R. 11453, says in section 204: "The Commission shall not issue a categorical ban of open-weight models under this section."
2. **Many bills treat both alike.** The second reader found no harder rule in nine of the printed bills, and in seven a sentence that protects or helps open models. A bill printed in both chambers counts twice there.
3. **Harder is not impossible.** The maker of an open model can test before release, collect reports, publish fixes and stop its own downloads. For several rules that may be enough.
4. **Many rules inside the eight bills are the same for both.** Registering, naming the computing power or handing in a plan is no harder for an open model.
5. **Agencies would write the details.** They could make a rule lighter for open models, or stricter.
6. **Several of the eight reach only the most powerful models.** The rules quoted from S. 5856, S. 6004, H.R. 9925 and H.R. 11453 are for such models or for systems that a commission names. H.R. 9925 is the narrowest: more than $5 billion in revenue. S. 5471 starts at a million monthly users in most cases. H.R. 9619 is only about chatbots.
7. **Two of the eight are close calls.** S. 5493 also stops AI that is used only inside a company, so its rule can hit both kinds alike. S. 2937 is a rule on who pays for harm, and it judges the AI as it was on the day of release.
8. **An open model has advantages under some rules, too.** Who keeps no chats has no chats to protect, to hand over or to delete.
9. **It is a reading, not a ruling.** No court or agency has said how these texts would be applied, and lawyers can disagree on each.

## How to check it

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

With `--papers FOLDER` it also finds every quotation, those on the card too, in the saved bills and reads sponsors, parties, days and status there again. It needs Python 3.11 or later and [Pillow](build/requirements.txt). Success ends with `count: PASS`. [Addresses, dates and file hashes](sources.tsv). `python3 -B build/draw_card.py --write` draws the card again. Three dots on the card mean that words of the bill are left out.
