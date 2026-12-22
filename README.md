# Khabar Hub

One repo for all the aggregator websites. Each has its own folder in `sites/`.

| Site | Folder | Path in the address |
|---|---|---|
| Front page | `sites/home` | `/` |
| My money rules | `sites/money-rules` | `/money/` |
| Investment Khabar | `sites/invest` | `/invest/` |

AI Khabar is still in its own repo, `ai-khabar`, and will move here later. The front page links to it.

## Publishing

Every change to `main` is checked and then published to `https://ironman8318.github.io/khabar-hub/` within a few minutes. If a check fails, nothing is published and the last good version stays online. Pull requests are checked but not published until you merge them.

Investment Khabar also collects fresh news about once an hour, on the same workflow. The "Update investment news" commits come from it, so run `git pull` before you push.

## Add a new site

1. Make `sites/NAME/site/` with an `index.html` in it. Use relative links, such as `./app.css`.
2. Add a line to `sites.json`: the folder name, and the path it should have in the address.
3. If it collects its own news, add its script to `.github/workflows/publish.yml`, next to the Investment Khabar one.
4. Link to it from `sites/home/site/index.html`.
