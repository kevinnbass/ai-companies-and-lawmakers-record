# Rate one Claude answer, and the whole chat is kept for up to 5 years

**When you rate one answer of Claude, thumbs up or thumbs down, Anthropic stores the entire related conversation for up to 5 years. And if your personal Claude account runs on your work email, an employer with Claude's Enterprise plan can claim the account, with a deadline at least 30 days out.**

![Anthropic's privacy page: rate one answer, and it stores the entire related conversation for up to 5 years](CARD.png)

## The numbers
| What | Number | Whose words |
|---|---|---|
| A conversation with a rated answer is stored for | up to 5 years | [Anthropic, "Is my data used for model training?"](https://privacy.claude.com/en/articles/10023580-is-my-data-used-for-model-training), March 16, 2026 |
| The same on a Team or Enterprise account | up to 5 years | [Anthropic, the same question for work accounts](https://privacy.claude.com/en/articles/7996868-is-my-data-used-for-model-training), August 18, 2026 |
| A chat that you delete leaves the back-end storage within | 30 days | [Anthropic, "How long do you store my data?"](https://privacy.claude.com/en/articles/10023548-how-long-do-you-store-my-data), July 1, 2026 |
| A chat used for training, with the training setting on, may be kept for | up to 5 years | the same page |
| A chat flagged by the safety system | up to 2 years, its scores up to 7 years | the same page |
| Deadline when an employer claims accounts | at least 30 days from the start of the claim | [Claude Help Center, "Respond to an Enterprise domain claim"](https://support.claude.com/en/articles/14625626-respond-to-an-enterprise-domain-claim-on-your-claude-account), December 23, 2026 |
| For comparison, reviewed feedback on Google's Gemini | up to 3 years | [Google, Gemini Apps Privacy Hub](https://support.google.com/gemini/answer/13594961?hl=en), December 14, 2026 |

Every row with its exact words: `tables/`.

## What it means
**The rating.** You rate one answer, but what is stored is the conversation around it, "including any content". Anthropic's terms of October 8, 2025 say that it may use feedback "however we choose", and that it will use what you gave feedback on for training even if you opted out of training. Giving feedback is voluntary.

**The work email.** An employer with the Enterprise plan that has verified its email domain can claim the personal accounts on that domain. You get an email and a banner in Claude.

![What happens when an employer claims a Claude account on a work email](CARD_2.png)

| What you do | What the employer can access | Your personal account |
|---|---|---|
| "Bring what you can" | what moves: most chats, with your ratings and comments in them. You can't pick which chats move | closes |
| "Start fresh" | nothing moves | closes |
| Nothing before the deadline | nothing moves | closes |

What is left in a closed account will be deleted under Anthropic's retention rules. A move can't be undone.

## What to do
1. **Don't rate a private chat.**
2. **Switch off training:** your name, Settings, Privacy, "Help Improve our AI models". Chats flagged by the safety system can still be used to train safety models. [Steps](https://privacy.claude.com/en/articles/12109829-how-do-i-change-my-model-improvement-privacy-settings)
3. **On a work email, export your chats:** Settings, Privacy, "Export data", on the web or in the desktop app. It doesn't work in the phone apps. The link comes by email, expires after 24 hours and may work only once, so download the file before you choose or the deadline passes. [Steps](https://support.claude.com/en/articles/9450526-export-your-claude-data)
4. **Keep private chats in an account on a private email address.** An employer's claim doesn't affect it. The email address of an existing account can't be changed, so that takes a separate account. [Anthropic on that](https://support.claude.com/en/articles/8452276-how-do-i-change-the-email-address-associated-with-my-account)

## What the other side says
- Anthropic says that it de-links feedback from your user ID, for example your email address, before it uses it, and that it doesn't combine feedback with your other conversations.
- It says that it uses "a combination of tools and automated processes to filter or obfuscate sensitive data" ([August 28, 2025](https://www.anthropic.com/news/updates-to-our-consumer-terms)).
- Raw content from connected services such as Google Drive isn't part of the feedback, unless it was copied into the chat.
- Enterprise claims come with notice and a choice, and choosing "Start fresh" keeps the old chats from the employer.

## What speaks against a big reading
- Two separate things stand here. The pages don't tie a rating to an employer's access, and a claim covers the account, not the feedback that Anthropic stores.
- A work email alone hands over nothing. Without a claim, a personal and a work account can exist side by side.
- Employers with the Team plan can't claim accounts.
- "Up to 5 years" is a maximum on one Anthropic page. Its retention page says "for 5 years".
- Anthropic isn't alone: Google keeps reviewed Gemini feedback and the conversations with it for up to 3 years.
- These are published rules. They don't say how many chats are stored this way, or how often employers claim accounts.

More in `LIMITS.md`.

## Sources
Every page with its address, its date, the day it was opened and the checksum of its text: `sources.tsv`. The passages used, word for word: `sources/passages.tsv`.

## How to check
`python3 build/count.py --check` reads the numbers out of the passages again and stops on any changed digit. `python3 build/count.py` writes the tables. Both need Python alone. To test the passages against Anthropic's pages, save the text of a page and add it, for example `--check train=page.txt`. `python3 build/draw.py` draws the cards (needs Pillow).
