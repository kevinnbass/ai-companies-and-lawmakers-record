# Two Senate bills get open-source AI right

![Two passages from two Senate bills, with the key words marked yellow. S. 5953, by Jim Banks, Republican, and Andy Kim, Democrat, gives the Commerce Secretary no power to regulate open-weight models. S. 5896, by Tom Cotton and Mike Rounds, both Republicans, tells the Secretary to support qualified open models.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

Open-source AI is AI that you can download and run yourself. The bills say "open-weight models" and "open artificial intelligence model." The weights are the file that you download.

Two bills in the Senate have a good sentence about it. One gives the government no power to regulate it. The other tells the government to support it. Neither is law, and both end with this Congress on January 3, 2027.

## The two sentences

**1. No power to regulate it.** [S. 5953, the Frontier Model Visibility Act](https://www.govinfo.gov/content/pkg/BILLS-119s5953is/xml/BILLS-119s5953is.xml), section 10(3), by Senator Jim Banks, Republican of Indiana, and Senator Andy Kim, Democrat of New Jersey, December 14, 2026:

> "Nothing in this Act shall be construed to— ... authorize the Secretary to regulate the development, release, distribution, modification, or use of open-weight models"

**2. An order to support it.** [S. 5896, the Open-Source AI Leadership Act](https://www.govinfo.gov/content/pkg/BILLS-119s5896is/xml/BILLS-119s5896is.xml), section 2, by Senator Tom Cotton, Republican of Arkansas, and Senator Mike Rounds, Republican of South Dakota, December 10, 2026:

> "The Secretary shall take any of the following actions as appropriate to support the adoption and use of qualified open models in interstate and foreign commerce"

In both bills the Secretary is the Secretary of Commerce. The second bill has a line against bans, too, in section 4: "Nothing in this Act may be construed to authorize the Secretary to ban, restrict, or otherwise make unavailable an open artificial intelligence model in interstate or foreign commerce."

**The twin in the House.** [H.R. 10152](https://www.govinfo.gov/content/pkg/BILLS-119hr10152ih/xml/BILLS-119hr10152ih.xml), by Rep. Gabe Evans, Republican of Colorado, August 27, 2026. Sections 2 and 4 are the same, word for word. On September 16, 2026 the House Committee on Energy and Commerce voted 26 to 21 to send it on ([status file](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/hr/BILLSTATUS-119hr10152.xml)).

[The sentences, their sponsors and addresses](tables/the_two_sentences.tsv)

## What the first bill does around its sentence

S. 5953 is a bill on reports. It covers makers of models at or near the frontier, or with a national security risk, that take in at least $500 million a year or spend at least $1 billion a year on models. The Secretary could add others with comparable models.

| Section | What it would do |
| --- | --- |
| 3(a), 3(c) | Reports at least every quarter: how the company guards its models, break-ins, how it measures risk |
| 3(d) | Word within 72 hours of a serious event, for example when a model is stolen |
| 4 | Examinations. Where the risk is substantial or imminent, examiners with access for 180 days at a time |
| 5 | Protection for employees who report a risk |
| 6 | An emergency order to stop an act: 30 days, renewable, 120 days at most unless the Secretary goes to court |
| 6(f) | No license needed before a model is made or released |
| 7(c) | Penalties up to $5 million for each violation, more for a knowing and willful one |
| 10(1) | No power to forbid or delay a model, except by the emergency order or under another law |
| 10(3) | **No power to regulate open-weight models** |

## What the second bill does around its sentence

S. 5896 lists six kinds of help: one point of contact, a review of the Secretary's programs, a search for barriers, agreements with companies, startups, agencies, states and foreign partners, policy, and ways to follow how much the models are used. "Qualified" models are made by a United States person, without a covered nation behind them. The bill also asks for public reports on the risks of open models from covered nations, every year for ten years. The [summary by Congress's own researchers](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/hr/BILLSTATUS-119hr10152.xml) names these nations for the House twin: China, Iran, North Korea and Russia.

[Every point with the bill's own words](tables/what_each_bill_would_do.tsv)

## What speaks against a big reading

1. **The first sentence binds only its own bill.** "Nothing in this Act" is about S. 5953. Section 10(4) leaves every other law as it is. A different law could still regulate open models.
2. **The bill doesn't say what "open-weight" means.** It defines "model" and "model weights," not "open-weight models."
3. **A company with an open model isn't free of the bill.** The sentence takes away a power over open-weight models. It doesn't say that their makers owe no reports. A company that meets the tests could still have to report.
4. **The emergency order is an open question.** Section 10(1) names it as an exception, section 10(3) names no exception. The bill doesn't say how the two fit when an order touches an open model.
5. **The order to support is soft.** The Secretary "shall" act, but "any of the following actions as appropriate" leaves the choice to the Secretary. The summary by Congress's own researchers says that Commerce "may take specified actions." The bill sets aside no money.
6. **The support is for American models only.** Open models from covered nations get risk reports instead. The line against bans in section 4 covers every open model.
7. **Both Senate bills are at the first step.** Each was read twice and sent to the Commerce Committee. Only the House twin has had a committee vote, and 21 members voted no.
8. **All three end on January 3, 2027.** The next Congress would have to bring them in again.

## How to draw the card again

```sh
python3 -B build/draw_card.py --write
```

It writes the card and both previews. The two passages, the sponsors, the sections and the days come out of [the table of the two sentences](tables/the_two_sentences.tsv), the letters out of `build/fonts`. The words are the bills' own, set in our type with our line breaks. The yellow is ours.

## How to check it

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

With `--papers FOLDER` it also finds every quotation in the saved bills, and reads the sponsors, the vote and the six kinds of help there again. It needs Python 3.11 or later and [Pillow](build/requirements.txt). Success ends with `count: PASS`. [Addresses, dates and file hashes](sources.tsv).

Another version of the card: [the words "regulate" and "support" as a drawing](CARD_v2.png), [in words](ALT_v2.txt), drawn by `build/draw_card_v2.py`.
