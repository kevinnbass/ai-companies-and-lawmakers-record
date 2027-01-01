# Connect Gmail to Google's AI, and strangers may read your mail

**If you connect Gmail to Gemini, Google's AI app, and send feedback on an answer, Google says that "human reviewers may also review some of your Gmail inbox". Even without feedback, human reviewers check a part of what Gemini processes from connected apps, and that can include an email itself. Chats that a reviewer has seen are kept for up to 3 years, even if you delete them.**

![Google's sentence on who may review a connected Gmail inbox, with the key words marked, and the 3 years for reviewed chats](CARD.png)

## Google's words

After feedback, or to address abuse or harm:

> If you submitted feedback, or we need to address abuse or harm, human reviewers may also review some of your Gmail inbox or Photos library media.

What reviewers can see without any feedback:

> Interactions, summaries, excerpts and inferences from your relevant emails and files.

> In some cases, for example, where the email or file is brief or particularly relevant to respond to the prompt, the summary may just be the email or file.

Google's own warning:

> Please don't connect your apps to Gemini Apps if they contain confidential information that you wouldn't want a reviewer to see.

![Google's warning about confidential information, the sentence that a summary may be the email itself, and the steps Google says it takes first](CARD_2.png)

## Every number

| What | Number | Note |
|---|---|---|
| Age for connecting Gmail to Gemini | 18 or over | personal Google accounts only, where the feature is offered |
| Age from which training on chat content is on by default | over 18 | a setting that can be switched off |
| Gemini history is deleted by itself after | 18 months | can be set to 3 or 36 months or switched off |
| Chats that a reviewer has seen are kept | up to 3 years | chats and related data, not the Gmail inbox |
| Reviewed feedback and its conversation are kept | up to 3 years | disconnected from the Google account |

## What it means in plain words

Gemini can use your Gmail to answer you, if you connect it. Google then has people check a part of what Gemini worked with. Usually that is your chat with the summaries and excerpts made from your mail. A summary can be the email itself. Once you send feedback, Google says its reviewers may go further and review some of the inbox.

Feedback starts with a click on "Good response" or "Bad response" under an answer. Deleting an email in Gmail, or disconnecting Gmail, doesn't delete anything from the Gemini history. That has to be deleted separately.

## What the other side says

Google says that it doesn't train its AI models directly on the Gmail inbox. It trains them on the summaries, excerpts and inferences made for an answer. It also says what happens before a review:

> Before trained service providers review interactions personalized using Connected Apps, we take steps to protect your privacy, such as disconnecting interactions from your Google Account and reducing personal information in this data, unless it's to address abuse or harm.

## What speaks against a big reading

- **It's a choice.** Nobody's Gmail is connected unless the user connects it, and it can be disconnected again.
- **"May" and "some".** Google describes what reviewers may do. It doesn't say that they read whole inboxes, or that every click on "Bad response" opens one.
- **Only a part is reviewed.** Google speaks of "a subset" and gives no size for it.
- **The 3 years are for reviewed chats and related data**, not for the inbox.
- **It is about Gemini Apps with connected apps.** Gemini inside Gmail, work and school accounts follow other pages.
- **One company's pages.** They don't show whether other AI companies do more or less of this.

More in `LIMITS.md`.

## Sources

1. Google, "About personalization with Connected Apps": https://support.google.com/gemini/answer/16836988?hl=en
2. Google, "Send feedback or report a problem with Gemini Apps": https://support.google.com/gemini/answer/13275746?hl=en
3. Google, "Connect your Google apps to personalize your Gemini experience": https://support.google.com/gemini/answer/16598406?hl=en
4. Google, "Manage & delete your history in Gemini Apps": https://support.google.com/gemini/answer/13278892?hl=en
5. Google, "Gemini Apps Privacy Hub", updated December 14, 2026: https://support.google.com/gemini/answer/13594961?hl=en

All as they stood on January 1, 2027. Addresses and checksums: `sources.tsv`.

## How to check

By hand: open source 1 and go to its last question, "Will human reviewers have access to my data?". The sentence on the Gmail inbox is the last one on the page.

`python3 build/count.py --check` makes the tables again and stops on one changed digit or word. With `personal=FILE` it also compares a page that you saved yourself. `python3 build/draw.py` draws the cards (needs Pillow).
