# Matlab Ki News

The front page and brand are called Matlab Ki News since 25 December 2026. The repository keeps its first name, `khabar-hub`.

One repo for all the aggregator websites. Each has its own folder in `sites/`.

| Site | Folder | Path in the address |
|---|---|---|
| Front page | `sites/home` | `/` |
| My money rules | `sites/money-rules` | `/money/` |
| Investment Khabar | `sites/invest` | `/invest/` |
| Market Khabar | `sites/market` | `/market/` |
| Political Khabar | `sites/politics` | `/politics/` |
| Scam Khabar | `sites/scams` | `/scams/` |
| Exam Khabar | `sites/exams` | `/exams/` |
| Cricket Khabar | `sites/cricket` | `/cricket/` |
| Health Khabar | `sites/health` | `/health/` |
| Career Khabar | `sites/careers` | `/careers/` |
| My feed | `sites/my` | `/my/` |

AI Khabar is still in its own repo, `ai-khabar`, and will move here later. The front page links to it.

My feed shows the reader's choices from all the sites on one page. It only reads what the other sites saved in the browser. `pages.mjs` gives it each site's name, colours and sections. `"private": true` in `sites.json` keeps it out of the sitemap.

## Publishing

Every change to `main` is checked and then published to `https://ironman8318.github.io/khabar-hub/` within a few minutes. If a check fails, nothing is published and the last good version stays online. Pull requests are checked but not published until you merge them.

The news sites also collect fresh news about once an hour, on the same workflow. They share one collector (`engine/`) and one page design (`sites/shared/`). The "Update news" commits come from it, so run `git pull` before you push.

## Pages for search engines

`node pages.mjs`, run after `python assemble.py`, adds to `_site`:

| Pages | Made from |
|---|---|
| `/money/...`, one per rule, and `/money/all/` | `sites/money-rules/site/rules.js` |
| `/scams/...`, one per trick | `guide` in `sites/scams/site/index.html` |
| `/exams/...`, one per exam | `sites/exams/dates.json` |
| `/market/stock-market-holidays-2027/` | `sites/market/holidays.json` |

It also puts the latest headlines inside each news page, and writes the link previews, `sitemap.xml`, `robots.txt` and `404.html`. A broken link inside the site stops the publish.

Never change the address (`u`) of a page that is already published. Add a date only from the official notice, or from two independent reports with `"official": 0`, and update `checked`.

**To move to your own domain:** change `url` in `site.json` (keep the last `/`), and `name` if the brand changes, then run `python tools/share_images.py` to redraw the share pictures. Set the same domain in the repository under Settings, Pages.

## Nightly review

A scheduled Claude task reviews the sites every night and makes a few improvements. Its decisions and history are in `REVIEWS.md`. Before it publishes, it runs every test and `python3 tools/check_pages.py`, which opens each page on a small phone screen.

## Visitor counter

`sites/shared/site/count.js` counts visits with [GoatCounter](https://www.goatcounter.com), without cookies. Put your GoatCounter code in `CODE` at the top of that file; while it is empty, nothing is counted. For each site you see:

| Name in GoatCounter | Meaning |
|---|---|
| `/cricket` | Visits |
| `back-cricket` | Visits from a browser that also came on an earlier day, once a day |
| `section-cricket-ipl` | A section was opened |
| `read-cricket` | A story or source link was opened |

What a reader picks or chooses is never sent.

## Add a new site

1. Make `sites/NAME/site/` with an `index.html` in it. Use relative links, such as `./app.css`, and add the `count.js` line from another site.
2. Add a line to `sites.json`: the folder name, and the path it should have in the address.
3. For a news site, give it a `feeds.json` and a `words.py` too, and copy the page from another news site. `engine/README.md` explains both. The collector finds it by itself.
4. Link to it from `sites/home/site/index.html`, and add its `key` to the list in the small script there. My feed picks it up by itself.
