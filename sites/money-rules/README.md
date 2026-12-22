# My money rules

Indian money rule changes (tax, PF, UPI, cards, loans), filtered to the reader's job, banks and cards. It is one file: `site/index.html`. Readers answer a few quick questions, see their next deadline, then open only the section they want.

The rules are typed in by hand in the `R` list in that file. They do **not** update by themselves.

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

SMS alert dates are per bank, in the `SMS` list.

When you change a rule, check it against an official source and update the "Rules checked" date in the footer.

Still on news reports only: SMS alerts (all banks except ICICI), HDFC UPI RuPay, SBI RuPay debit charges and the old-regime investment date.
