# The news engine

`collect.py` runs for every folder in `sites/` that has a `feeds.json`, and writes that site's `site/data/news.json`. The page itself is shared: `sites/shared/site/khabar.js` and `khabar.css`.

## A news site has three files

**`feeds.json`**: a list of `source` (name shown) and `url`. Optional: `hint` (section to use when the headline names none), `place` (state to use when it names none), `max` (most stories per run).

**`words.py`**: how headlines are sorted. Only the headline is read. Patterns are lists of words separated by `|`.

| Name | Meaning |
|---|---|
| `SECTIONS` | Section id and its words. The first match wins |
| `MUST` | Words a headline needs to be considered at all |
| `BIN`, `BIN_IF` | Thrown out and counted; the page shows the number for the last day |
| `BIN_ANY` | `False` counts only headlines that also match a section |
| `NOISE` | Left out without counting |
| `KINDS`, `OTHER_KIND` | The label on a story. If `OTHER_KIND` is `None`, a story with no label is left out |
| `WEIGHT`, `FADE_HOURS` | How much a kind of story counts, and how fast stories sink |
| `DAILY_CAP` | Most stories of one kind per section per day |
| `MANY` | `True` lets a reader follow several places, such as companies, and lets a headline name several. Set `many:1` in the page too |
| `PLACES`, `PER_PLACE` | A second choice, such as state, IPL team or industry, and how many stories each keeps. Name it in the page with `placeName`, `placeAsk` and `placeText` |
| `SAME` | Names, such as exams. Two reports with the same label that share one join more easily |
| `PER_NAME`, `NOT_NAMES` | Most stories in one section that may name the same person, and the capitalised words, such as teams, that are not people |
| `LAST_DATE` | `True` finds the last date to apply or object in each report and saves it as `end`. The page shows it, puts a last date that is today or tomorrow on top, and drops an "Apply" story once the date has passed |
| `KEEP_DAYS`, `PER_SECTION`, `PER_SOURCE` | Days kept, stories per section, stories per publisher in a section |

**`site/index.html`**: the colours, wording and pictures, in `window.SITE`.

## Changing a word list

Add the real headline that went wrong to `test_engine.py`, change the words, then run `python -m unittest` in this folder.

The sites show a headline, a snippet of up to 180 characters and a link. Some publishers limit commercial use of their feeds, so check their terms before you add ads.
