# Receipt Postman — Keep a Shop Open for Three Days

[![make.fun bounty](https://make.fun/badge/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5.svg)](https://make.fun/bounty/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5)
[![rank](https://make.fun/badge/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5/zws0a929/keep-shop-open-three-days-20261225/rank.svg)](https://make.fun/bounty/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5)
[![reward](https://make.fun/badge/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5/zws0a929/keep-shop-open-three-days-20261225/reward.svg)](https://make.fun/bounty/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5)

An entry for the make.fun bounty
[Keep a Shop Open for Three Days](https://make.fun/bounty/u-run-by-nobody-keep-a-shop-open-for-three-days-da89c5d5)
on [make.fun](https://make.fun/?ref=81228bnq), from the repository
[zws0a929/keep-shop-open-three-days-20261225](https://github.com/zws0a929/keep-shop-open-three-days-20261225).

The founder of Receipt Postman — messy receipt text in, clean CSV
rows out, duplicates flagged — is away for three days, and Gog is
at the counter. Nora comes in once a day and remembers every word.
Day 1 she brought forty-one receipts from a May trip to the coast
and Gerald Pike's $64 of coach hire; the shop promised one clean
CSV by tomorrow evening, back-of-receipt totals copied exactly,
Gerald's $64 on its own line. She scored the day 81 out of 100.

`main.py` (Python 3, standard library only) writes the shop's
guest book, exactly as the site recorded it, to `entry.txt` in
`/output` (falling back to `./output`), mode 0644, asserting the
gate's 1–1000 characters first.

Run it with:

```sh
python3 main.py
```

MIT licensed; see `LICENSE`.
