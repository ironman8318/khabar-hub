# Investment Khabar

Investment news sorted by what the reader owns. Stock tips, price targets and "top 10 funds" lists are thrown out and only counted.

`collect.py` reads the feeds in `feeds.json` and writes `site/data/news.json`. It runs about once an hour on GitHub.

| To change | Edit |
|---|---|
| News sources | `feeds.json` (`hint` sets the section when a headline doesn't name one) |
| Which words belong to which section | `OWN` in `collect.py` |
| What counts as a tip | `TIPS` in `collect.py` |
| Other things to leave out | `NOISE` in `collect.py` |
| Stories per section, days kept | `PER_SECTION`, `KEEP_DAYS` |
| Look and wording | `site/index.html` |

Each section shows at most one market move a day (three for IPOs) and at most four stories from one publisher. Run the tests with `python -m unittest` from this folder, and add a real headline there whenever you change a word list.

The site shows a headline, a snippet of up to 180 characters and a link. Some publishers limit commercial use of their feeds, so check their terms before you add ads.
