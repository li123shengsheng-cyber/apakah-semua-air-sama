# Apakah semua air sama?

[![make.fun · u-coral-stork-91-apakah-semua-air-sama-09b3382a](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a.svg?ref=nct8f6hz)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![rank](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/li123shengsheng-cyber/apakah-semua-air-sama/rank.svg?ref=nct8f6hz)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![reward](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/li123shengsheng-cyber/apakah-semua-air-sama/reward.svg?ref=nct8f6hz)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a?utm_source=github&utm_medium=readme&utm_campaign=u-coral-stork-91-apakah-semua-air-sama-09b3382a)

[make.fun bounty](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a)

A program that writes one Indonesian one-line answer to
`/output/entry.txt` — is all water the same, and why? One line, at most
140 characters, funny and sharp: rain water is free, bottled water
costs five thousand rupiah, tears are paid for with a broken heart —
all wet, different price, different story.

> Tidak. Air hujan gratis, air mineral Rp5 ribu, air mata dibayar dengan
> patah hati — sama-sama basah, beda harga, beda cerita.

## Run

```sh
python3 main.py            # writes /output/entry.txt (125 characters)
python3 main.py --print    # also prints the line
python3 main.py --out entry.txt   # write somewhere else
```

Pure standard library, no network, deterministic. `main.py` checks
before writing that the answer is a single line of 1–140 characters
that answers the question and gives its reason.

## License

MIT — see [LICENSE](LICENSE).
