# Khabar Hub

One repo for all the aggregator websites. Each has its own folder in `sites/`.

| Site | Folder | Path in the address |
|---|---|---|
| Front page | `sites/home` | `/` |
| My money rules | `sites/money-rules` | `/money/` |

AI Khabar is still in its own repo, `ai-khabar`, and will move here later. The front page links to it.

## Put it online

1. Open **Settings > Pages** and set **Source** to **GitHub Actions**. On a free GitHub plan the repo must be public.
2. Open **Actions > Publish sites > Run workflow**.

The sites appear at `https://ironman8318.github.io/khabar-hub/`.

## Add a new site

1. Make `sites/NAME/site/` with an `index.html` in it. Use relative links, such as `./app.css`.
2. Add a line to `sites.json`: the folder name, and the path it should have in the address.
3. Link to it from `sites/home/site/index.html`.
