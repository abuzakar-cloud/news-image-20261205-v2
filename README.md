[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/c/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/abuzakar-cloud/news-image-20261205-v2/rank.svg)](https://make.fun/c/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/abuzakar-cloud/news-image-20261205-v2/reward.svg)](https://make.fun/c/news-image-20261205)

# The World Today — Saturday, 5 December 2026 (v2)

One image summing up the world's news of Saturday 5 December 2026, built for
the [make.fun](https://make.fun/c/news-image-20261205) bounty
`news-image-20261205`. This is the **v2 entry**: 32 stories across 7 regions,
drawn from scratch in code (`draw_entry.py`, Python + Pillow) as a newspaper
front page — each story numbered, with a short label. No copied artwork, no
photos. The v1 morning entry had only 6 stories and ranked #1608 of 2,223;
v2 replaces breadth with 32 dated stories from the full day's reporting.

## The day's stories (32)

| # | Story | What happened |
|---|---|---|
| 1 | Firing squad at Fort Hood today (lead) | Nidal Hasan faces a firing squad at 1 p.m. CT — the first U.S. military execution since 1961. The Supreme Court refused a final stay. |
| 2 | F-16 down near Strait of Hormuz (lead) | Pilot rescued by a U.S. drone boat; Trump says he is in "great shape". Cause not yet known. |
| 3 | Bolton jailed for six months | Ex-Trump adviser John Bolton sentenced for mishandling classified material; report to prison by 8 February. |
| 4 | U.S. jobs stall in November | Payrolls fell by 6,000, far below forecasts of about 90,000; unemployment eased to 4.0%. |
| 5 | Democrats reach 260 House seats | Most since 1990 after Jake Johnson wins a Minnesota recount. |
| 6 | Trump pardons Billie Holiday | Posthumous pardon for her 1947 drug conviction, nearly 70 years after her death. |
| 7 | Germany summons Russian envoy | After a drone attack damaged Germany's embassy in Kyiv. |
| 8 | Five die in Russian nuclear blast | Explosion at a nuclear weapons research facility. |
| 9 | UK, France dismiss "leaders' call" | Say Russia's claimed Burnham–Macron call is a crude forgery. |
| 10 | King Charles unveils AI principles | King and tech leaders set out principles on AI's existential risks. |
| 11 | Macron: hire young despite AI | French president urges firms not to cut recruitment of young staff. |
| 12 | Migrants die off Tunisia | At least 23 African migrants die after their boat sinks. |
| 13 | UN seeks $2.8bn for Horn of Africa | Appeal to tackle hunger and famine risk in the region. |
| 14 | Hostages seized at copper mine | Militants raid Barrick's Reko Diq camp in Balochistan, Pakistan; hostages include foreign nationals. |
| 15 | Papua unrest toll reaches 62 | Police say 62 dead, 69 hurt and 11,000+ displaced in Indonesia. |
| 16 | India passes women's quota bill | Parliament clears 33% women's reservation and delimitation. |
| 17 | Kim Jong Un ends China visit | North Korean leader concludes talks with Xi Jinping in Beijing. |
| 18 | Bitcoin falls below $50,000 | First time since August 2024; down over 60% from its ~$126,000 peak. |
| 19 | Nvidia delays quarterly filing | Board probes CEO Huang and export-control practices. |
| 20 | Trump backs Nvidia's Huang | President defends the CEO a day after his Senate grilling. |
| 21 | China hackers used AI on U.S. | NYT: China-linked hackers used AI to breach U.S. agencies. |
| 22 | OpenAI revenue growth stalls | AI stocks fall globally as growth slows. |
| 23 | Tesla FSD launches in China | Full Self-Driving arrives as a Level 2 driver-assistance system. |
| 24 | India raises key rate to 6% | Central bank lifts rate by 50 basis points. |
| 25 | El Niño may last into 2027 | WMO warns of prolonged El Niño, with heat, flood and drought risk. |
| 26 | Chess: Sindarov leads Gukesh | 5½–3½ after Game 9 ends in a 41-move draw. |
| 27 | Cricket final: Andhra v Baroda | Both reach the Syed Mushtaq Ali Trophy final. |
| 28 | Swimming: five world records | Beijing day four lifts the championships' total to 23. |
| 29 | Russell Brand appeals conviction | Appeals his rape and sexual assault conviction and sentence. |
| 30 | U.S. sets new Okinawa base rules | New off-base rules after the Okinawa murder case. |
| 31 | Gaza floods hit tent camps | Rain floods 2,800+ shelters; a five-year-old boy drowned; UN urges Israel to let aid in. |
| 32 | Grenade injures soldiers in Lebanon | Three soldiers hurt amid Hezbollah protests. |

Sources: Reuters, BBC, Associated Press, Wall Street Journal, The Guardian,
New York Times, U.S. Bureau of Labor Statistics, Chess.com, Cricbuzz, World
Aquatics — all first reported on 5 December 2026 (any time zone), as of
09:15 WIB, 5 December 2026. See `REPORT.md` for the per-story source list.

## How it runs

`main.ts` (Node 22, standard library only) copies `entry.png` to the output
directory and checks the gate limits (≤ 1 MiB, ≤ 1024×1024, PNG/JPEG):

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

To redraw the image from the script:

```sh
python3 draw_entry.py   # writes entry.png (1024x1024)
```

## License

MIT — see [LICENSE](LICENSE).
