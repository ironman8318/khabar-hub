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

- Pull request 2 (My money rules): a tax scheme for missed foreign assets that closes on 31 December 2026, and ₹100 a day for late refunds. The first is only useful if it is merged before then.

Ideas that need a yes: a new web address, anything that costs money, ads, logins, or collecting reader details.

## Ideas for later

Good points that were not done yet, best first.

- Join the same event across two sections, such as the RBI bond rules in both Bonds and Stocks on Investment Khabar.
- Market Khabar, Rules and holidays: one event can take four cards, such as SEBI and Sundaram-Clayton or SEBI's trading curbs for company staff on 24 December 2026.
- Career Khabar: thin sections on some days (two stories each in Pay and Office). Look for a better source.
- Cricket Khabar: the same news from two papers in different words still makes two cards, such as Ben Stokes and Nicholas Pooran as IPL captains.
- ThePrint's feeds (two on Political, one on Health), Bar and Bench and ETCISO (Scam) come back empty in some updates since 22 December 2026, then work again. Remove or replace one only if it stays empty for several days.
- Scam Khabar: a politician's court case (Karti Chidambaram, visa case, 26 December 2026) sat in "Jobs", where readers can't protect themselves from anything. Leave out such cases for every party.
- Scam Khabar: RBI rule news fills "UPI and bank" on some days, and "Stay safe" is sometimes on a story with no advice in it, such as a film star's court case about deepfakes.

## Said no

Points that were considered and turned down, with the reason.

- Live headlines on every front page card: ten more headlines is the plain feed the owner does not want, and it would slow the first page. "My feed" does this job since 26 December 2026.
- My feed in the sitemap: it is empty for a search engine, so it is kept out.
- Joining reports when only a name and a few words match: it hid real news under the wrong story, such as one bank's new deposit under a comparison of all banks. (Exam reports may join on the exam's name and the same label, because two different exams are now always kept apart.)

## Log

Newest first: date, what changed, why, and the commit.

**27 December 2026.** Pictures: front page, Health, Investment, Scam, Career and My money rules. Used Investment and Career Khabar as a reader, making choices and reloading. Read the headlines of all eight news sites; only ThePrint (three feeds) and ETCISO on Scam were empty.
- Health Khabar: "Hospitals and schemes" opened with the health minister's diary, "Nadda recalls former Prime Minister Vajpayee" (labelled "Alert") and "Nadda visits Kalighat temple". A minister's name alone no longer brings a story in. An ambulance story said "Research", and a drug lobby's complaint said "Alert"; both are fixed. Commit "Keep the health minister's diary".
- Investment Khabar led the page with "Budget 2027: What Parents Want", labelled "Rule or tax". Wishes for the Budget are no longer called rules; more of them will come before 1 February. Also fixed, words with two meanings: a murder suspect's bail "bond" in Bonds, "self reliance" under Reliance, "wakes up" under Uttar Pradesh. "U.P." and "Keralam" now count as the states. Commit "Stop calling Budget wishes rules".
- Career Khabar: "Hiring" is now only for hiring, not for the IIT-Accenture row, the risks of AI in recruitment or horoscope checks. A mine blast ("toxic gas") and a rocket "campus" are left out. Commit "Say Hiring only".
- Not done: joining the same event across sections, because wrong labels mislead more than a repeat does.

**26 December 2026.** Pictures: front page, Health and My feed. Used Health, Political, My money rules and My feed as a reader, making choices and coming back a day later. Read the headlines of all eight news sites; only ThePrint (three feeds) and ETCISO on Scam were empty.
- New page "My feed" (`/my/`): up to 3 stories from each site where the reader has chosen something, what is new since the last visit, and the next money dates. A daily reader had to open up to nine sites to see their own news. The front page shows a link to it only after a choice is made. To undo it, revert the commit "Add My feed".
- Wrong labels: Health Khabar said "Alert" for a court payout to a doctor's family, and Market Khabar said "Down" on a day the Sensex rose. On Political Khabar, Congress's candidate list said "Decided" but AAP's did not; now every party's list does. Claims by an MLA or MP named at the end of a headline go in the bin. A list of FD rates from 30 October is left out. Commit "Fix wrong labels, claims and repeats".
- A publisher's own near copy within 12 hours is left out, such as Straive's IPO and the NEET PG percentile. Same commit.

**25 December 2026.** Pictures: front page, Investment, Market, Career and Scam. Used Market Khabar as a reader, with choices saved earlier. Read the headlines of all eight news sites; only ThePrint (one feed on Political, one on Health) was empty.
- Market and Investment Khabar promise no tips, but brokers' favourites and index targets still got in, such as "ICICI Securities favours HAL, BEL" and "Nifty 50 target 2027". They now go in the bin. FDs and savings on Investment Khabar opened with three stories that were not about FDs (income tax dates, a tax case and US rates). Those are left out, so some sections are shorter. Commit "Keep brokers' favourites".
- Scam Khabar: bank and company loan frauds, a port tax fraud, a visa fraud and an exam cheating gang are left out, because readers can't protect themselves from those. "Digital arrest scam: man loses Rs 1.37 crore" no longer says "Caught", which came from the word "arrest". Commit "Keep company loan frauds".
- Political Khabar no longer says "Decided" for a party's campaign song or for a refusal to reply. A cash reward for slapping an MLA and a leader's attack line go in the bin, by the same rule for every party. Career Khabar no longer says "Hiring" when hiring falls, and four reports of the SpiceJet pay protest are one card. Exam Khabar leaves out a court case about riots. Commit "Fix wrong labels and repeats".
- My money rules now says the UPI merchant fee is on hold. The owner approved pull request 1.
- Not done: "My feed" stays first on the list, because broken promises about tips mattered more tonight.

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
