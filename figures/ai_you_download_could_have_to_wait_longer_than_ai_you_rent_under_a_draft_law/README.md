# Under a draft law, the most powerful AI could have to wait longer if you can download it than if you rent it

![Two bars on one scale. To sell you access: 30 days plus 15, 45 days. To let you download it: 30 days plus 15 plus 15 more, 60 days. Below them the draft's rule on the last 15 days, with two passages marked.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

The SAFE AI Act is a [discussion draft](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf) that Representatives Sara Jacobs (D-CA), Celeste Maloy (R-UT) and Don Beyer (D-VA) [released on December 2, 2026](https://sarajacobs.house.gov/news/press-releases/reps-sara-jacobs-celeste-maloy-don-beyer-release-discussion-draft-text-of-bold-bipartisan-ai-safety-legislation). It covers the makers of the most powerful AI.

Under section 301 such a company would have to tell a government office, called CAISI, before it launches a new model, give the office access to it, and then wait. The office would test the model during the wait.

The wait would run from the notice, and it would be 30 days until a rule sets another period. The director of the office could add up to 15 days once, for a reason given in writing. That goes for every launch.

The director could add up to 15 days a second time only if the launch would "release the model weights" so that the company couldn't stop people from using them later. The weights are the file that people download.

| Launch | First period | First extension | Second extension | Longest under section 301 |
| --- | ---: | ---: | ---: | ---: |
| Sell access on the company's servers | 30 | 15 | 0 | 45 days |
| Release the file for good | 30 | 15 | 15 | 60 days |

[The table](tables/longest_wait.tsv) · [the rules word for word](tables/the_rules.tsv)

## The draft's words

From section 301, pages [46](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=46) and [47](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=47).

**First period, (f)(2):**

> Until a rule under paragraph (1) first takes effect, the applicable notice period is 30 days.

**First extension, (g)(1):**

> The Director may extend a notice period once, by not more than 15 days, for cause stated in writing to the covered developer.

**Second extension, (g)(2):**

> Where the deployment would release the model weights of a frontier model such that the covered developer could not thereafter prevent their further use, the Director may extend the notice period a second time, by not more than 15 days, for cause stated in writing.

The paragraph has one more sentence: it "does not apply to a notice under subsection (d)". Subsection (d) is about AI that does AI research largely by itself.

**No early start, (f)(3):**

> A covered developer may not deploy the model, or begin the activity, before the applicable notice period, including any extension under subsection (g), expires.

**Another first period, (f)(1):**

> The applicable notice period is the period prescribed by the Director by rule, which shall be not less than 15 days and which may differ among covered risk domains, classes of frontier models or covered systems, and types of deployment or activity.

**No approval, (j):**

> Nothing in this section conditions a deployment, or the commencement of an activity, on the approval of CAISI. An extension under subsection (g) does not condition a deployment or activity on such approval.

## What speaks against a big reading

1. **The draft names its reason in the rule itself.** The second extension is for a release after which the company "could not thereafter prevent" further use. Access on a server can be cut off later. A file that people have downloaded can't be called back.
2. **It is a draft.** It has no bill number, and its authors asked for feedback. The words can change before it is filed.
3. **It is no ban on open models.** It is a wait with an end, and the section requires no approval.
4. **The difference isn't automatic.** Without an extension both kinds of launch wait 30 days. As long as those 30 days hold, the difference is at most 15 days. Each extension needs a reason in writing.
5. **The 30 days may not last.** The rule that sets the first period is due 18 months after the law is passed (section 905, [page 104](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=104)). The waits start when the examinations start, which is also set for 18 months (section 905(b)(2), [page 105](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=105)). With a rule of 15 days, the longest waits would be 30 and 45 days. With a longer first period they would be longer. The rule could also set different first periods for different kinds of launch, so the difference could be more or less than 15 days. The second extension would stay for the file alone.
6. **A wait isn't always a delay.** A company could give its notice early and finish its other work while the days run.
7. **It covers few companies.** A covered model was trained with at least 10^26 computing operations, and the company spent at least $100 million on training AI in 12 months (section 4, [page 8](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=8)). Whoever changes such a model is covered from $10 million on ([page 9](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=9)). The director could adjust these lines and add models by what they can do.
8. **"Sell" and "download" are our words.** The rule asks whether the company could still prevent use. Free access on its servers would have the shorter wait. A file handed to a customer in a way that the company can still cut off would have it, too.
9. **One open question.** The draft doesn't spell out how the wait would run for a company that first sells access to a model and later releases the file of the same model. A change in how a model is launched can need a notice of its own if the company's safety plan or the federal requirements call for a new evaluation (section 3(21)(B), [page 6](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=6)). The 45 and 60 days here are two ways to launch one new model, each counted from its own notice.
10. **Other sections could stop a launch for longer than 60 days.** The director could write that a model's safeguards fall short, and that notice could halt it for up to 90 days without a court (section 405, pages [59](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=59) and [60](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=60)). A court order (sections 704 and 705) or an emergency order (section 706) could stop one, too. These could reach both kinds of launch. For the file there is more: a letter with findings could stop its release (section 703, [page 84](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=84)), and each company's safety plan would have to name the abilities beyond which it won't release the file (section 205(b)(8), [page 37](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=37)).

The authors' own [section-by-section summary](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act_section_by_section.docx) says of section 301: "The default notice period is 30 days, with bounded extensions." It also says: "Developers must wait out the applicable period, but deployment does not require CAISI approval." It doesn't mention that the second one is for the release of the file alone.

A second rule in the same draft, on what a letter from the government would stop, has [its own page](https://github.com/kevinnbass/ai-companies-and-lawmakers-record/tree/main/figures/a_company_could_still_sell_its_ai_but_not_give_it_away_under_a_draft_law).

## How to check it

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

With `--papers FOLDER` it finds every quoted passage in the saved draft, on its page, and in the summary. The folder needs the draft as `safe_ai_act.pdf` and the summary as `safe_ai_act_section_by_section.docx`. It needs Python 3.11 or later, [Pillow](build/requirements.txt) and `pdftotext`. `python3 -B build/draw_card.py --write` draws the card again. Success ends with `count: PASS`. [Sources with file hashes](sources.tsv).
