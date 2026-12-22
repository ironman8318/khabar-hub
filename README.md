# Khabar Hub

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

AI Khabar is still in its own repo, `ai-khabar`, and will move here later. The front page links to it.

## Publishing

Every change to `main` is checked and then published to `https://ironman8318.github.io/khabar-hub/` within a few minutes. If a check fails, nothing is published and the last good version stays online. Pull requests are checked but not published until you merge them.

The news sites also collect fresh news about once an hour, on the same workflow. They share one collector (`engine/`) and one page design (`sites/shared/`). The "Update news" commits come from it, so run `git pull` before you push.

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
4. Link to it from `sites/home/site/index.html`.
