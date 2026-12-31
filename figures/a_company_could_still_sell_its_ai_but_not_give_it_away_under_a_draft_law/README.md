# Under a draft law, a company could still sell its AI but not give it away

![Title: Flagged AI could still be sold, but not given away. Below it the whole section 703 of the draft, with two passages marked: may not release the model weights, and until the Director has accepted a remediation plan.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

The SAFE AI Act is a [discussion draft](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf) that Representatives Sara Jacobs (D-CA), Celeste Maloy (R-UT) and Don Beyer (D-VA) [released on December 2, 2026](https://sarajacobs.house.gov/news/press-releases/reps-sara-jacobs-celeste-maloy-don-beyer-release-discussion-draft-text-of-bold-bipartisan-ai-safety-legislation). It covers the makers of the most powerful AI.

A government office in the Commerce Department, called CAISI, would check whether those companies keep to their own safety plans. If it finds that one didn't, or that the plan falls short, it would send a findings letter (section 702, [pages 80 and 81](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=80)).

If the letter is about an AI model, section 703 would stop the company from releasing the model's weights in a way that it can't undo. The weights are the file that people download. Section 703 doesn't mention access to the same model on the company's servers. So the letter alone wouldn't stop the company from selling access, but would stop it from putting the file online for everybody.

## Section 703, whole

> SEC. 703. RELEASE OF MODEL WEIGHTS PENDING REMEDIATION.
>
> Where CAISI has transmitted a findings letter under section 702 concerning a frontier model, the covered developer may not release the model weights of that model such that it could not thereafter prevent their further use until the Director has accepted a remediation plan under that title addressing each finding concerning that model, or has determined in writing that the findings do not bear on the risks presented by the release.

[Page 84 of the draft](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=84). The authors' own [section-by-section summary](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act_section_by_section.docx) puts it this way: "Prevents irreversible release of model weights after a relevant findings letter until the Director accepts a remediation plan or determines that the findings do not bear on release risks."

There are two ways out: the director accepts a plan that addresses each finding about the model, or writes that the findings have no bearing on the risks of the release. The director would have 30 days to accept or reject a plan (section 702(b)). If the 30 days pass without an answer, the plan isn't approved, and the company can demand a decision within 15 days (section 103(g), [page 20](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=20)).

The government would have to keep the findings letter confidential, with listed exceptions such as courts, committees of Congress and state attorneys general (section 903, [pages 99 to 101](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=99)).

## What else in the draft could stop an AI

| Section, page | What | Who decides | Could stop selling access | Could stop giving out the file | Until | The draft's words |
| --- | --- | --- | --- | --- | --- | --- |
| [703, p. 84](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=84) | A findings letter about the AI | The government office sends the letter | no | yes | The director accepts a plan for each finding, or writes that the findings do not bear on the risks of the release | "may not release the model weights of that model such that it could not thereafter prevent their further use" |
| [205(b)(8), p. 37](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=37) | The line in the company's own safety plan above which it does not release the file | The company sets it, raising it needs approval (section 207(b)); breaking it is a violation (section 701(a)) | no | yes | The director approves a higher line | "the capability thresholds beyond which the covered developer will not release the model weights of a frontier model to any person outside the covered developer and its affiliates" |
| [301, p. 46 and 47](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=46) | The notice before a launch, 30 days until a rule sets the period, with extensions | The director can extend for cause stated in writing | yes, at most 45 days | yes, at most 60 days | The days run out. No approval is needed | "Nothing in this section conditions a deployment, or the commencement of an activity, on the approval of CAISI." |
| [205(b)(5), p. 36](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=36) | The halting conditions in the company's own safety plan | The company, under its plan | yes | yes | As the plan says | "the conditions and methods under which the covered developer will halt the development, internal deployment, or external deployment of a frontier model" |
| [202(b)(5), p. 29](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=29) | Halting conditions in the federal safety requirements, still to be written | The director, by rule | yes | yes | As the rule says | "required conditions for halting development, internal deployment, or external deployment" |
| [202(g), p. 31](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=31) | Federal requirements on releasing the file, still to be written | The director, by rule | no | depends on the rule | As the rule says | "shall address the release of the model weights of a frontier model to persons outside the covered developer and its affiliates" |
| [405, p. 60 and 61](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=60) | An adequacy notice, or an objection to a company's safety case: a safeguard is not good enough | The director | yes | yes | The safeguard is good enough, at most 90 days without a court | "the covered developer shall halt the development, evaluation, internal deployment, and external deployment of the identified model beyond the point at which the mitigation is required" |
| [702(b), p. 81](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=81) | Corrective action after a rejected plan | The director | depends on the order | depends on the order | The finding is closed | "upon rejection shall direct the corrective action required and the period for taking it" |
| [704(a)(3), p. 84](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=84) | A court order | A federal judge, on a suit by the Attorney General or a state attorney general (section 705(b)) | yes | yes | The court decides | "to obtain an order blocking or halting the development or deployment of a frontier model, in whole or in part" |
| [704(a)(4), p. 85](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=85) | A court order because a foreign affiliate keeps the company from complying | A federal judge, on a suit by the Attorney General | yes | yes | The court finds that the company complies | "the deployment in interstate or foreign commerce of the United States of any frontier model of the covered developer or its affiliates" |
| [706, p. 88 and 89](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=88) | An emergency order | The Secretary of Commerce, on the director's recommendation | yes | yes | 72 hours, longer only through a court | "temporarily halt, in whole or in part, the development, internal deployment, or external deployment of the model" |

[The table](tables/what_could_stop_an_ai.tsv) · [the section](tables/the_section.tsv)

Two of the eleven would stop the release of the file and leave access on the company's servers alone: the findings letter, and the line that a company draws in its own safety plan. Six could stop both. The notice before a launch delays both. What a corrective order or the federal requirements on releasing the file would stop depends on how they are written.

## The wait before a launch

Under section 301 a company would tell the government before it launches a new model. Until a rule sets the period, it is 30 days. The director could add up to 15 days for a stated reason. If the company would release the file for good, the director could add up to 15 more.

| Launch | First period | First extension | Second extension | Longest |
| --- | ---: | ---: | ---: | ---: |
| Sell access on the company's servers | 30 | 15 | 0 | 45 days |
| Release the file for good | 30 | 15 | 15 | 60 days |

[The table](tables/longest_notice.tsv). These are the longest periods until a rule sets another one, and no forecast. The section requires no approval.

## What speaks against a big reading

1. **The draft names its reason in the section itself.** The stop is for a release after which the company "could not thereafter prevent" further use. Access on a server can be cut off later. A file that people have downloaded can't be called back. Whoever finds that difference decisive will find section 703 sensible.
2. **It is a draft.** It has no bill number, and its authors asked for comments. The words can change before it is filed.
3. **It is no ban on open models.** The stop needs a findings letter about the model, and it has two ways out. The plan has to be accepted. The repair doesn't have to be finished.
4. **It covers few companies.** A covered model was trained with at least 10^26 computing operations, and the company spent at least $100 million on training AI in 12 months (section 4, [pages 8 and 9](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=8)). Whoever changes such a model is covered from $10 million on. The director could adjust these lines and add models by what they can do. The draft names no model and no company.
5. **Selling could be stopped, too.** An adequacy notice, a court, an emergency order, the federal requirements or the company's own plan could halt both. After a rejected plan the director could order corrective action, and that could reach the servers.
6. **"Sell" and "give away" are our words.** The section asks whether the company could still prevent use. A sale of the file for good would be stopped as well, and free access on the company's servers wouldn't be. Open models are the ones whose file is given out for good.
7. **The letter has to be about the model.** A finding about the company's paperwork may not be. And section 208(a)(6) says that the result of the review of a filed plan doesn't condition deployment. Whether a letter from that review alone would set off section 703 is a question that the draft leaves open. A letter after an evaluation or an examination is the clear case.
8. **A file that is already out stays out.** Section 5(b) says that a company doesn't have to recall weights that it can't reasonably get back.
9. **Rules on releasing weights have a limit.** Section 202(g)(2) allows no restriction under that subsection that isn't based on what the model can do in a listed field of risk, such as biological weapons or cyberattacks.
10. **It would start late and end.** The first examinations are due 18 months after the law is passed, and the rules end after ten years unless Congress renews them (sections 905 and 907).

## What happens next

Nextgov/FCW [reported on December 4, 2026](https://www.nextgov.com/artificial-intelligence/2026/12/bipartisan-house-proposal-looks-create-frontier-ai-safety-requirements/417586/) that the three want to introduce the bill formally in the next Congress, which begins on January 3, 2027.

## How to check it

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

With `--papers FOLDER` it finds every quoted passage in the saved draft, on its page, and in the summary. The folder needs the draft as `safe_ai_act.pdf` and the summary as `safe_ai_act_section_by_section.docx`. It needs Python 3.11 or later, [Pillow](build/requirements.txt) and `pdftotext`. Success ends with `count: PASS`. [Sources with file hashes](sources.tsv).
