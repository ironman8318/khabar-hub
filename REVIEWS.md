# Nightly reviews

A scheduled Claude task reviews the sites every night from several points of view, keeps the points that hold up, and makes the best few improvements. This file is its memory: read it before deciding anything, and don't reopen a decision without new evidence.

To undo a change, ask Claude to revert that night's commit. To steer the reviews, edit the lists below.

## What the owner has decided

- Readers see only the news that affects them. Personal choices come first.
- Lively and colourful, not a plain feed. Information in sections, never everything at once.
- Reliable above all. Official sources where possible, and say so when it is only news reports.
- No stock tips, price targets, miracle cures or political shouting. They are counted and left out.
- Plain, simple English.
- Free hosting on GitHub for now. The brand and web address will change once the owner buys a domain.
- AI Khabar stays in its own repo until the owner moves it.
- On 22 December 2026 the owner said that adding a site, removing a site and changing the brand name no longer need their yes. At most one such change a night, with a strong reason in the log. They like the name "Matlab Ki News" and plan to buy matlabkinews.in.
- GitHub's own timer has not started the news update, so a separate scheduled Claude task starts it every 3 hours from 6:39 am to 9:39 pm. This is settled: only mention it if news on main is more than 12 hours old.

## Waiting for the owner

Ideas that need a yes: a new web address, anything that costs money, ads, logins, or collecting reader details.


## Ideas for later

Good points that were not done yet, best first.

- One "My feed" page that mixes a reader's choices from all the sites. Suggested 22 December 2026.
- Exam Khabar: put a last date that falls today above older news. On 22 December "First up" was yesterday's CLAT story while UPSC NDA and CDS forms closed that day.
- Political Khabar: "Coming up" is given to any headline with the word "to", so some ordinary news gets it.
- Join the same event across two sections, such as the RBI bond rules in both Bonds and Stocks on Investment Khabar.
- Career Khabar: thin sections on some days (one story in Pay, two in Office). Look for a better source.

## Said no

Points that were considered and turned down, with the reason.

- Live headlines on every front page card: ten more headlines is the plain feed the owner does not want, and it would slow the first page. "My feed" is the better answer.
- Joining reports when only a name and a few words match: it hid real news under the wrong story, such as one bank's new deposit under a comparison of all banks.

## Log

Newest first: date, what changed, why, and the commit.

**22 December 2026.** Pictures: front page, Political, Scam, Exam and My money rules. Used Political Khabar as a reader. Read the headlines of all eight news sites; every source was working.
- Repeated stories: reports of one event in different words now join into one card, using the closest match (in a trial on tonight's news, Karnataka's delimitation vote went from three cards to two and Steve Smith's PSL deal from four to two). Exam and deposit headlines that only share stock phrases stay apart. Commit "Join more reports of the same event".
- Political Khabar no longer says "Decided" for a case filed, an arrest, a bill just brought in or a planned protest. The rule is the same for every party. Film earnings, a bus accident and similar strays are left out of Market, Health, Exam, Career and Cricket. Commit "Stop calling a filed case".
- Front page on a phone: cards sit two in a row, so the page is less than half as long and four sites show almost at once. Commit "Show the front page cards two in a row".
