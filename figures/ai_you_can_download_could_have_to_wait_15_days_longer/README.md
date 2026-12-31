# AI you can download could have to wait 15 days longer. The sponsors' guide doesn't say so.

![Two lines from the same notice to the government. Use it online: 30 days, at most 45. Download it: 30, 45, at most 60 days. Below them the draft's own print on the second extension, its condition marked yellow.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

The SAFE AI Act is a [discussion draft](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=46) of Representatives Sara Jacobs (D-CA), Celeste Maloy (R-UT) and Don Beyer (D-VA), [released on December 2, 2026](https://sarajacobs.house.gov/news/press-releases/reps-sara-jacobs-celeste-maloy-don-beyer-release-discussion-draft-text-of-bold-bipartisan-ai-safety-legislation). A company with a new top AI model would have to tell a government office, CAISI, and then wait before release.

## The clock

| Release | First period | First extension | Second extension | Longest under section 301 |
| --- | ---: | ---: | ---: | ---: |
| Use on the company's servers | 30 | 15 | 0 | 45 days |
| Download that the company can no longer stop | 30 | 15 | 15 | 60 days |

Every extension is the director's choice and needs cause stated in writing. [The table](tables/the_clock.tsv)

## What the draft says

First period, [page 46](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=46):

> Until a rule under paragraph (1) first takes effect, the applicable notice period is 30 days.

First extension, page 46:

> The Director may extend a notice period once, by not more than 15 days, for cause stated in writing to the covered developer.

Second extension, pages 46 and [47](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=47):

> Where the deployment would release the model weights of a frontier model such that the covered developer could not thereafter prevent their further use, the Director may extend the notice period a second time, by not more than 15 days, for cause stated in writing. This paragraph does not apply to a notice under subsection (d).

Model weights are the files that you download. Subsection (d) is about AI that does AI research largely by itself.

## What the guide says

The sponsors' offices published a [section-by-section guide](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act_section_by_section.docx) with the draft. On the wait it says:

> The default notice period is 30 days, with bounded extensions.

It gives no number of extensions and doesn't say that the second one is only for a release that can't be undone. It does say that no approval is needed:

> Developers must wait out the applicable period, but deployment does not require CAISI approval.

In its part on the safety requirements (section 202) it does name the difficulty of taking a release back:

> Rules for releasing model weights must account for foreseeable modification, the durability of safeguards, and the difficulty of reversing a release

## The second hold, section 703

[Page 84](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=84):

> Where CAISI has transmitted a findings letter under section 702 concerning a frontier model, the covered developer may not release the model weights of that model such that it could not thereafter prevent their further use until the Director has accepted a remediation plan under that title addressing each finding concerning that model, or has determined in writing that the findings do not bear on the risks presented by the release.

There are two ways out: the government accepts a plan that addresses each finding about the model, or it determines in writing that the findings don't bear on the risks of the release. The guide describes this section:

> Prevents irreversible release of model weights after a relevant findings letter until the Director accepts a remediation plan or determines that the findings do not bear on release risks.

## What a download is for

[University Hospital Bonn](https://arxiv.org/pdf/2604.22768#page=3) in Germany runs open AI on its own server, "now a permanent service for over 10,000 University Hospital Bonn employees". Its authors write that services like ChatGPT and Gemini are offered through the cloud and "require data to leave the hospital network" (page 2). For the pilot it used DeepSeek-R1, a Chinese model. The paper also says that a model on local hardware isn't safe by that alone, and that free conclusions from findings had the most critical errors. That model is already out. It is an example of the use, not of a model that this draft would hold.

## What speaks against a big reading

1. **It is a draft.** It has no bill number and there has been no vote.
2. **Both kinds could come out on the same day.** Without an extension both wait 30 days, and a company could give its notice early.
3. **Section 301 requires no approval.** "Nothing in this section conditions a deployment, or the commencement of an activity, on the approval of CAISI." ([page 47](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=47))
4. **The reason stands in the rule.** Access on a server can be cut off later. The company can't call back a file that people have downloaded.
5. **The first 30 days can change.** The director would set the period by rule, at 15 days or more, and it may differ by type of release ([page 46](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=46)). 45 and 60 hold for as long as the 30 do.
6. **Other sections could stop both kinds, and for longer.** A written notice that safeguards fall short could last up to 90 days without a court (pages [59](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=59) and [60](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=60)). Courts and emergency orders come on top.
7. **It covers few companies.** The model test starts at 10^26 computing operations, the company test as a rule at $100 million of training in 12 months ([page 8](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=8)). Whoever changes such a model is covered from $10 million on ([page 9](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=9)).
8. **It wouldn't start at once.** The waits begin when the examinations begin, which the draft sets for 18 months after it becomes law (pages [104](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=104) and [105](https://sarajacobs.house.gov/imo/media/doc/safe_ai_act.pdf#page=105)).
9. **A top model can need far more than a home computer.** The hospital's pilot needed a server with eight graphics processors of 80 GB each. "Your own computer" means one that you or your firm control.

An [earlier page](https://github.com/kevinnbass/ai-companies-and-lawmakers-record/tree/main/figures/ai_you_download_could_have_to_wait_longer_than_ai_you_rent_under_a_draft_law) has section 301 in more detail, and [another](https://github.com/kevinnbass/ai-companies-and-lawmakers-record/tree/main/figures/a_company_could_still_sell_its_ai_but_not_give_it_away_under_a_draft_law) has section 703.

## How to check it

```sh
python3 -B build/count.py --check
sha256sum -c MANIFEST.sha256
```

With `--papers FOLDER` it looks up every passage in the saved papers, on its page (needs `pdftotext`). It needs Python 3.11 or later and [Pillow](build/requirements.txt), and ends with `count: PASS`. [Passages](tables/passages.tsv) · [Sources with file hashes](sources.tsv)
