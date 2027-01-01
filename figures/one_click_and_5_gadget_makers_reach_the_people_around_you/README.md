# You agree once, and five gadget makers' terms reach the people around you

**The doorbell, the TV, the car, the toy robot and the baby monitor have one thing in common in their makers' own terms of 2025 and 2026: one person agrees, and other people are in it. Ring has you agree "on behalf of yourself, all members of your household, and all other people and entities that use your Products". A video shared through Ring, also by link, gives the company a "perpetual, irrevocable" right to use and publish it. GM may keep whether the passenger's seat belt was latched for up to 6 years. Each of these has its condition, and it stands in the table.**

![The clause of Ring's Terms of Service on shared videos, with the words "via a share link", "perpetual, irrevocable" and "for any purpose in any media" marked](CARD.png)

![Five makers, one passage each, with the words marked that name the other people: household, another device, passenger seatbelts, other nearby persons, your baby](CARD_2.png)

## Who else is in it

| Product | Who else | Only if |
|---|---|---|
| Ring doorbell | everybody in the household, and everybody who uses the doorbell | you use the doorbell |
| VIZIO TV | the owner of a phone on the same internet connection | somebody turns on Viewing Data, and the phone has its location turned on |
| GM car | the passenger | the car is enrolled in OnStar |
| Miko robot | people near the robot | somebody talks to the robot |
| Owlet baby monitor | the baby | a parent uses the monitor |

The exact words, and how to stop each one: `tables/1_who_else_is_in_it.tsv`.

## The numbers

| What | Number |
|---|---|
| How long GM may keep the seat belt data | 6 years |
| How long GM may keep the precise location | 3 years |
| How long GM may keep hard braking, high speed and late-night driving | 6 months |
| How long Miko records after the speaker stops | 10 seconds |
| Without use for this long, a Miko account counts as inactive | 24 months |
| How fast Miko deletes after a verified request of a parent | 45 days |

GM's three periods are "up to" and run from the day of collection. Legal duties can make them longer.

## What it means in plain words

- **Ring.** Whoever uses the doorbell agrees for the household, too. A video that you share through Ring, by link or on its Neighbors app, falls under a right that the terms call perpetual and irrevocable. It is for Ring to use, change, publish and pass on. If somebody else is in the video, the terms leave any required consent to you.
- **VIZIO.** Viewing Data recognizes what is on the screen. It is off until somebody turns it on. When it is on, an advertiser that is a data partner may check, in the aggregate, whether a phone that shares the TV's internet address visited a store after an ad. When it is off, the clicks are still collected, and a click can show which movie was picked.
- **GM.** When a car is enrolled in OnStar, GM may collect whether the driver's or the passenger's seat belt is latched. OnStar isn't available without that consent. GM asks owners to inform the people they let use the service.
- **Miko.** The robot listens for its wake words all the time and records for ten seconds after the speaker stops. Voices nearby can be on it. The sound is deleted, the text stays without personal data until the account is deleted. A parent has to consent for the child. For others, the terms say that you may need to inform them and get any consent required by law.
- **Owlet.** The monitor can collect heart rate, oxygen level and sleep. Owlet may use data to "develop and train artificial intelligence and machine learning models", to the extent the law permits. The policy doesn't say which data.

## What the other side says

- **Ring:** "You may delete your recordings from a Subscription Plan at any time by accessing your account."
- **VIZIO:** the summary reports are made "without connecting the information to any known person". Turning Viewing Data off deletes its past logs. Without Viewing Data, the movies you pick aren't used for recommendations or ads.
- **GM:** the seat belt data is there "to provide safety services (e.g., automatic crash response)", and the consent can be withdrawn at any time.
- **Miko:** the sound is deleted right after it has become text, and "Child's Personal data is not used for any AI model training." The robot's training on voices and faces is done and kept on the device, the policy says.
- **Owlet:** it uses data for research and development "to the extent permitted under applicable laws", and an account can be deleted.

## What speaks against a big reading

- These are five makers' terms, not a test of their devices. A right in the terms is not proof that it was used.
- Nobody compared these five with other makers. Others have terms of their own, carmakers such as Tesla too.
- Every line has a condition. Without OnStar, a shared video or Viewing Data, that line doesn't apply.
- "One yes for everybody" is an opinion about the five together. GM and Miko do tell the owner to inform other people.

More in `LIMITS.md`.

## Sources

1. Ring, "Terms of Service", November 6, 2025: https://ring.com/terms
2. Ring, "Privacy Notice", June 5, 2026: https://ring.com/privacy-notice
3. VIZIO, "Privacy Policy", December 10, 2026: https://www.vizio.com/en/terms/privacy-policy
4. General Motors, "U.S. Consumer Privacy Statement", June 17, 2026: https://www.gm.com/privacy-statement
5. General Motors, "OnStar Services Consent", no date on it: https://www.onstar.com/legal/user-terms/onstar-services-consent
6. Miko, "Privacy Policy" with "Data Retention & Deletion Policy", March 30, 2026: https://miko.ai/pages/privacy-policy
7. Owlet, "Privacy Policy", July 2026: https://owletcare.com/pages/privacy

## How to check

- `python3 build/count.py --check` makes the three tables again from `sources/`, tests every number against the words it comes from and against this page, and stops on one changed digit.
- `python3 build/count.py --check --papers FOLDER` also looks up every quotation in the pages that you saved yourself. Save them as `ring.html`, `vizio.html` and so on, the names are in the first column of `sources.tsv`.
- `python3 build/draw.py` draws both cards (needs Pillow).
- `tables/3_what_the_terms_say.tsv` has all quotations, each with its place.
