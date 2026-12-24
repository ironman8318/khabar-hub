# Nightly reviews

A scheduled Claude task reviews the sites every night from several points of view, keeps the points that hold up, and makes the best few improvements. This file is its memory: read it before deciding anything, and don't reopen a decision without new evidence.

To undo a change, ask Claude to revert that night's commit. To steer the reviews, edit the lists below.

## What the owner has decided

- Readers see only the news that affects them. Personal choices come first.
- Lively and colourful, not a plain feed. Information in sections, never everything at once.
- Reliable above all. Official sources where possible, and say so when it is only news reports.
- No stock tips, price targets, miracle cures or political shouting. They are counted and left out.
- Plain, simple English.
- The design, chosen on 23 December 2026 after an audit. Don't change the fonts, colours or page order without strong new evidence; small fixes are fine:
  - The news is on the first screen of a phone. The reader's choices are one line that opens.
  - Baloo 2 for names and titles, Anek Latin for headlines, Mukta for the rest.
  - One colour for each site (`--ground`, with its dark `--deep`), the same on its front page card. No separate colour for each section.
  - Sections show up to 3 real headlines under a dark bar. Headlines are the biggest text after the page title.
- The brand is "Matlab Ki News", changed from Khabar Hub on 25 December 2026 because the owner is starting to promote it on Instagram. This is final. The sites keep their own names, such as Market Khabar.
- Free hosting on GitHub for now. The web address changes to matlabkinews.com once the owner has bought it. Until then, never show or link to matlabkinews.com, because it is not theirs yet.
- The `instagram/` folder, if it exists, belongs to another job. Leave it alone.
- AI Khabar stays in its own repo until the owner moves it.
- On 22 December 2026 the owner said that adding a site, removing a site and changing the brand name no longer need their yes. At most one such change a night, with a strong reason in the log.
- GitHub's own timer has not started the news update, so a separate scheduled Claude task starts it every 3 hours from 6:39 am to 9:39 pm. This is settled: only mention it if news on main is more than 12 hours old.

## Waiting for the owner

Ideas that need a yes: a new web address, anything that costs money, ads, logins, or collecting reader details.


## Ideas for later

Good points that were not done yet, best first.

- One "My feed" page that mixes a reader's choices from all the sites. Suggested 22 December 2026.
- Join the same event across two sections, such as the RBI bond rules in both Bonds and Stocks on Investment Khabar.
- Career Khabar: thin sections on some days (one story in Pay, two in Office). Look for a better source. The SpiceJet pay protest also sits in both Pay and Your rights at work.
- Cricket Khabar: the same news from two papers in different words still makes two cards, such as Ben Stokes and Nicholas Pooran as IPL captains.
- ThePrint's feeds (two on Political, one on Health) and Bar and Bench come back empty in some updates since 22 December 2026, then work again. Remove or replace one only if it stays empty for several days.
- Scam Khabar: some stories are not about tricks on ordinary people, such as a tax refund fraud at a port or an exam cheating gang.

## Said no

Points that were considered and turned down, with the reason.

- Live headlines on every front page card: ten more headlines is the plain feed the owner does not want, and it would slow the first page. "My feed" is the better answer.
- Joining reports when only a name and a few words match: it hid real news under the wrong story, such as one bank's new deposit under a comparison of all banks. (Exam reports may join on the exam's name and the same label, because two different exams are now always kept apart.)

## Log

Newest first: date, what changed, why, and the commit.

**24 December 2026.** Pictures: front page, Political, Cricket, Health and one Exam section. Used Cricket Khabar as a reader, with choices saved earlier. Read the headlines of all eight news sites; only ThePrint and Bar and Bench were empty.
- Political Khabar gives "Coming up" and "Decided" only to news that is that. "BJP workers sprinkle Gangaajal on road after Rahul Gandhi's visit to Asansol" said "Coming up", and "UDF's decisive win" said "Decided". The rule is the same for every party. A party leader's claim at the end of a headline now goes in the bin. On Health Khabar, a figure given by the Centre is no longer called "Rules and services", a court's questions are no longer called "Research", and a "fertilizer jihad" claim is left out. Commit "Give Coming up, Decided".
- Exam Khabar: when a last date is extended, the newest report leads the card. The UPSC NDA and CDS card still had the headline "Last date to apply today" from 22 December, beside the new date of 24 December. Two more ways of writing a last date are now read, and three stories that were not about exams are left out. Commit "Let the report of an extended last date lead".
- Cricket Khabar: at most two stories in a section may name the same player. Seven of the nine Women stories were about Smriti Mandhana. A short section is better than a repeated one. Commit "Stop one player from filling a section".
- Not done: "My feed" stays first on the list for later, because wrong labels and dates mattered more tonight.

**23 December 2026.** Pictures: front page, Market, Career and Exam. Used Exam Khabar as a reader, with choices saved earlier. Read the headlines of all eight news sites; every source was working.
- Exam Khabar shows the last date to apply on each story. A last date that is today or tomorrow goes on top, and an "Apply" story goes away once its date has passed or a newer report extends it. Just after midnight the site still said "Last date to apply today" for UPSC NDA and CDS forms that had closed, while CMAT, closing that day, was hidden. The dates come from the news reports, and the page still asks readers to confirm them. Commit "Show the last date to apply".
- Exam Khabar repeats itself less: two reports of the same step of the same exam join (CUET PG, UPSC NDA and ICAI CA went from two cards to one each). Same commit.
- Corrected word lists now reach stories that are already saved. Before, an old section or company stuck for days: City Union Bank stories showed under Bank of Baroda and PNB, and a Google court settlement sat in Visas. Also fixed: a hiring freeze labelled "Hiring", a share price target, a CEO's life story in IPOs, and a study on fewer deaths labelled "Alert". Commit "Let corrected word lists reach saved stories".

**22 December 2026.** Pictures: front page, Political, Scam, Exam and My money rules. Used Political Khabar as a reader. Read the headlines of all eight news sites; every source was working.
- Repeated stories: reports of one event in different words now join into one card, using the closest match (in a trial on tonight's news, Karnataka's delimitation vote went from three cards to two and Steve Smith's PSL deal from four to two). Exam and deposit headlines that only share stock phrases stay apart. Commit "Join more reports of the same event".
- Political Khabar no longer says "Decided" for a case filed, an arrest, a bill just brought in or a planned protest. The rule is the same for every party. Film earnings, a bus accident and similar strays are left out of Market, Health, Exam, Career and Cricket. Commit "Stop calling a filed case".
- Front page on a phone: cards sit two in a row, so the page is less than half as long and four sites show almost at once. Commit "Show the front page cards two in a row".
