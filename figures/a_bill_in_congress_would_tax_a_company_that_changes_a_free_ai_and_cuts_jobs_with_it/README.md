# Change a free AI and cut jobs: a bill would tax you

![The bill's tax rate against unemployment, drawn as one solid shape that rises to the right: flat at 2% up to 5% unemployment, a slow climb to 7%, a jump there, then a steep climb through 12% at 10% unemployment and on past the edge of the picture.](CARD.png)

[The card in words](ALT.txt) · [What this page does not show](LIMITS.md) · [390 px](preview390.png) · [1000 px](preview1000.png)

A free AI here is an open model: anybody can download it, run it and change it.

[H.R. 10044](https://www.govinfo.gov/content/pkg/BILLS-119hr10044ih/xml/BILLS-119hr10044ih.xml), the AI Tax and Work Protection Act, came into the House on August 6, 2026. It is by Rep. Greg Casar, a Democrat from Texas. [Six more Democrats](https://www.govinfo.gov/bulkdata/BILLSTATUS/119/hr/BILLSTATUS-119hr10044.xml) had signed on by December 18, 2026. It would put a new section 4491 into the tax code. The bill ends with this Congress on January 3, 2027.

## Who would pay

Two things have to come together, by paragraph (b)(6). A covered person is one that

> (A) develops a foundation model, sells access to a foundation model, or modifies an existing open-weight foundation model, and (B) generates revenue from a covered transaction or uses the foundation model to reduce the workforce of such person.

"Or" in part (A) means that changing a downloaded model is enough for it. The company doesn't have to have trained a model. Part (B) then asks for revenue or cut jobs.

| What a company does with a big AI | It cuts jobs with it | It sells the use of it to others | Neither |
| --- | --- | --- | --- |
| It only rents the AI | not on the list; the AI company owes the tax on its sale | on the list, it sells access | not on the list; the AI company owes the tax on its sale |
| It downloads a free AI and leaves it as it is | not on the list | on the list, it sells access | not on the list |
| **It downloads a free AI and changes it** | **owes the tax** | owes the tax | owes nothing |

The table is our reading of paragraphs (b)(2) and (b)(6). The change decides the first column. In the second column a company would owe the tax without a change, too.

**What "modifies" means, the bill doesn't say.** It has no smallest change. The nearest words are in its meaning of an open-weight model, whose parameters are public, "allowing developers and researchers to run, fine-tune, or adapt the model."

## How much

The tax is the greater of two amounts, by paragraph (b)(1):

1. a rate on "the fair market value of the tokens processed by the taxpayer in covered transactions". Tokens are the pieces of data, such as text or images, that go into a model and come out of it. The Treasury would work out what a token is worth, with the Commerce Department (subsection (e)).
2. a rate on what the company takes in for AI services in covered transactions, plus the value of such dealings with related companies.

A company that uses its changed AI only inside, and cuts jobs with it, has no sales of it. The first amount is then the one that counts.

| Unemployment | Rate on the value of the tokens | Rate on the sales |
| ---: | ---: | ---: |
| up to 5% | 2% | 3% |
| 6% | 3% | 4% |
| 7% | 4% | 5% |
| 8% | 8% | 9% |
| 9% | 10% | 11% |
| 10% | 12% | 13% |

Up to 7% the rate rises by one point for each point of unemployment over 5%. Past 7% it is the base rate plus twice the distance from 5%, so it jumps by two points there. [More steps](tables/the_rates.tsv). The bill sets no top rate.

**Which unemployment counts:** the Labor Department's measure U-4, for the year in which it was highest among the three calendar years before. Years that began before the bill became law don't count (paragraph (b)(5)).

## What is out

- Models below the size line: 10^25 operations in training, or the number that the Treasury sets for a comparable ability (paragraph (b)(7)).
- Use for research and development by governments, colleges and universities, federally funded research centers and 501(c)(3) nonprofits (paragraph (b)(2)(B)). Their other uses aren't out.
- Everything in the first year after the bill would become law (section 101(c)).

The money would go into a trust fund for a federal jobs program (sections 201 and 202). [Every passage used here, word for word](tables/the_words.tsv).

## What speaks against a big reading

1. **Closed AI is taxed, too, at the same rates.** Whoever develops a big model or sells access to one is on the list. The bill isn't aimed at open models alone.
2. **Changing a free AI alone costs nothing.** Without sales of its use and without cut jobs no tax is due.
3. **A company that rents may pay in the end.** The AI company owes the tax on its sale and may put it into the price.
4. **Few models are that big.** Many free models are trained with less than 10^25 operations. The Treasury could set another number.
5. **The rates of 12% and 13% need 10% unemployment.** Up to 5% they are 2% and 3%.
6. **The Treasury may leave out unemployment** that comes from "a war, pandemic, or any other massive economic shock unrelated to the use of artificial intelligence" (subsection (c)).
7. **Whoever only publishes a free model,** earns nothing with it and cuts no jobs with it, owes nothing.
8. **It is a bill.** It was sent to two committees on the day it came in. No later step stands in its status file.

## How to check it

```sh
python3 -IB build/count.py --check
sha256sum -c MANIFEST.sha256
```

It needs Python 3.11 or later and [Pillow](build/requirements.txt), works out every rate again from the bill's formula, finds each long quotation of this page in the table, draws the card again and compares it with the saved one. With `--papers FOLDER` it also finds every quotation in the saved bill. Success ends with `count: PASS`. [Addresses, dates and file hashes](sources.tsv).

To draw the card and its two previews again from [the table of the rates](tables/the_rates.tsv):

```sh
python3 -IB build/draw_card.py --write
```
