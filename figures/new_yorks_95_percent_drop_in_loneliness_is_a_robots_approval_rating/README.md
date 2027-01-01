# New York's 95% drop in loneliness is a robot's approval rating

**On August 1, 2023, the New York State Office for the Aging announced that an AI companion robot, ElliQ, "Shows 95% Reduction in Loneliness". In the one-page report attached to the announcement, 95% is the share of users who called the robot helpful.**

![The headline of August 1, 2023, "95% Reduction in Loneliness", above the caption of the attached report, "95% of clients report that ElliQ is helpful in reducing loneliness and improving wellbeing"](CARD.png)

## What the report counted
| Question in the chart | Very helpful | Helpful | Not helpful | Printed over the bars |
|---|---|---|---|---|
| Reducing Loneliness | 59% | 37% | 4% | 96% |
| Improving Wellness | 76% | 19% | 5% | 95% |

The printed numbers are "very helpful" and "helpful" added up: 59 + 37 = 96, and 76 + 19 = 95. The axis of the chart reads "Percentage of users".

## What each percentage was said of
| When | Who | Percent | Said of | Exact words |
|---|---|---|---|---|
| August 1, 2023 | New York State Office for the Aging | 95% | a reduction in loneliness | "NYSOFA's Rollout of AI Companion Robot ElliQ Shows 95% Reduction in Loneliness" |
| July 2023 (file name) | New York State Office for the Aging and ElliQ | 95% | clients | "95% of clients report that ElliQ is helpful in reducing loneliness and improving wellbeing" |
| data to July 2024 | Intuition Robotics | 93% | a reduction in loneliness | "The latest data reveals a sustained 93% reduction in loneliness among participants, maintaining the initial success rate reported two years ago." |
| February 2026 | Intuition Robotics | 94% | clients | "94% of clients say they feel less lonely. That's an improvement over last year's already strong result of 93%." |
| October 8, 2026 | New York State Office for the Aging | 94% | users | "94% report feeling less lonely" |
| standing on January 1, 2027 | New York State Office for the Aging | 95% | a reduction in loneliness | "NYSOFA issued a report showing a 95% reduction in loneliness and great improvement in well-being among older adults using the platform." |

## What it means
A 95% reduction in loneliness is the size of a drop. To know it, somebody has to measure how lonely people were before and how lonely they are after. The report gives neither. It gives the share of users who rate the robot helpful, and that is a share of people.

One user may feel a little less lonely and another one much less. Both count the same in such a rating.

## The same thing a year later
![The maker's report with data to July 2024, "a sustained 93% reduction in loneliness", above its next report, "94% of clients say they feel less lonely. That's an improvement over last year's already strong result of 93%."](CARD_2.png)

Intuition Robotics, the company that makes ElliQ, wrote of "a sustained 93% reduction in loneliness" in its report with data to July 2024. Its next report, of February 2026, compares 94% of clients who "say they feel less lonely" with "last year's already strong result of 93%". There the 93% stands beside a share of people.

## What the other side says
- The director of the office in the announcement of 2023: "We had high hopes for the efficacy of ElliQ, but the results that we're seeing are truly exceeding our expectations". And: "The data speaks for itself, and the stories that we're hearing from case managers and clients around the state have been nothing short of unbelievable."
- The office on October 8, 2026: "94% report feeling less lonely". That wording counts people.
- The caption of the report of 2023 says plainly that 95% of clients "report that ElliQ is helpful". Everybody who opened the attachment could read it.

## What speaks against a big reading
- The ratings are very good. Only 4% called the robot not helpful for loneliness. Nothing here says that it doesn't help.
- "95% reduction in loneliness" can be a clumsy way of saying that 95% of users feel less lonely. The announcement doesn't explain it.
- The announcement speaks of "data reports from the NYSOFA pilot", in the plural. One is attached. No paper here says what others hold.
- The state's own later wording is the right one.
- It is one program with about 800 to 900 people.

More in `LIMITS.md`.

## Sources
1. New York State Office for the Aging, announcement of August 1, 2023: https://aging.ny.gov/news/nysofas-rollout-ai-companion-robot-elliq-shows-95-reduction-loneliness
2. The report attached to it: https://aging.ny.gov/nysofa-and-elliq-engagement-report
3. Intuition Robotics, report on two years, data to July 2024: https://aging.ny.gov/transforming-care-older-adults-two-years-success-ny-older-adults-living-elliq
4. Intuition Robotics, report on three years, February 2026: https://aging.ny.gov/transforming-care-older-adults-three-years-success-ny-older-adults-living-elliq
5. New York State Office for the Aging, announcement of October 8, 2026: https://aging.ny.gov/news/nysofa-extends-partnership-provide-elliq-ai-companion-program-older-adults-announces-new
6. New York State Office for the Aging, page of the ElliQ program: https://aging.ny.gov/elliq-proactive-care-companion-initiative

Every address, day and checksum: `sources.tsv`.

## How to check
By hand: open the announcement (1), then the report (2), and read the caption at the lower left. `python3 build/count.py --check` adds up the bars again and stops on any changed number. `python3 build/count.py` writes the tables. Both need Python alone. `python3 build/draw.py` draws the cards (needs Pillow).
