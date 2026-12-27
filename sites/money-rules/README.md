# My money rules

Indian money rule changes (tax, PF, UPI, cards, loans), filtered to the reader's job, banks and cards. The rules are in `site/rules.js`; the page itself is `site/index.html`. Readers answer a few quick questions, see their next deadline, then open only the section they want.

A daily scheduled task in Claude looks for new official notices and opens a pull request when something changed. Nothing reaches the site until you merge it.

Each rule is one entry in the `R` list.

| Field | Meaning |
|---|---|
| `g` | Section: `tax`, `bank`, `cards`, `pf` or `loans` |
| `k` | `due` act by this date, `chg` rule starts, `live` already in force, `wait` announced only |
| `d` | The date, as `YYYY-MM-DD` |
| `on` | Who sees it |
| `h`, `t`, `b`, `f` | Headline on the home page, card title, one-line summary, big figure |
| `x`, `a` | What changes, what to do |
| `o` | `1` only if you read it on the regulator's, government's or bank's own page. `0` shows "News reports" |
| `s` | Source links |
| `u`, `q`, `w` | Its own page: the address, the title and who it is for. Never change `u` once published, because search engines and shared links point to it |
| `m` | Optional questions and answers for that page. Same rule: only what the source says |

SMS alert dates are per bank, in the `SMS` list.

When you change a rule, check it against an official source and update `CHECKED` at the top of `rules.js`. Then run `node sites/money-rules/check_rules.mjs`.

Still on news reports only: SMS alerts (all banks except ICICI), HDFC UPI RuPay, SBI RuPay debit charges, the UPI merchant fee being put on hold, the ₹100 a day for failed payments, the IndianOil Kotak fee waiver and the old-regime investment date.
