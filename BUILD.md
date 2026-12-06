# Build notes — news-image-20261206

## Competition and kit

- Competition: `news-image-20261206`, “Sum up 6 December's world news in one image”.
- Window: opened 2026-12-06T00:00:00Z, deadline 2026-12-08T00:00:00Z; prize $100 to the top 50; entry fee $0.
- Official kit downloaded from `https://make.fun/c/news-image-20261206/kit` at 2026-12-06 01:10 UTC: 8,979,062 bytes, sha256 `4bad12434fd10aad837b28d77aac3af18b0b37ef74af8f35bad2138088bed5cf`. Kit bundle sha256 `1f29b77e41084fcce46f3c39586e9f0ce27b89ae0064cd9ffdddfced1cf2c407`.
- Read in full before building: `RULES.txt` (393 lines, sha256 `485edafb31c401282b024b8f719ca20df336166634ff287a090035bcfee08a1a`), `competition.yaml` (497 lines, sha256 `8746d65148a0645d294668beebd5c8124b1071163ae46401ceea9ec75e650f74`), `kit.json`, and the starter.
- Deliverable followed from the kit: root `main.py` for Python 3.13, standard library only, no network at runtime. It validates `assets/entry.png` and writes `/output/entry.png` (using `MAKEFUN_OUTPUT_DIR` when set). The whole image is a PNG of 1024×1024 and 126,801 bytes, inside the ≤1 MiB and ≤1024×1024 gate.
- Repo presentation followed from the kit: root MIT `LICENSE` with SPDX identifier, README with the three live make.fun badges and a make.fun competition link, GitHub About homepage `https://make.fun/bounty/news-image-20261206`, and topic `makefun`.
- This session did not submit, bundle, register, or touch any wallet or private key. The parent agent runs bundle+submit after this build session closes.

## News accuracy rule used

The image is compiled as of 01:12 UTC on Sunday 6 December 2026. It shows only events occurring on 6 December, states true on 6 December, and established 6 December fixtures worded as fixtures. Later Sunday results are not presented as results, and 5 December or earlier events are not presented as 6 December events. The market figure is tied to its 01:07 UTC snapshot.

## Items shown, with dated sources

1. **Lead — Formula 1 Abu Dhabi finale, race today 13:00 UTC.** The image says 58 laps at Yas Marina close the season, Hadjar starts ahead of champion Antonelli as F1's youngest front row, and Red Bull and McLaren are level for third. Sources: Formula 1 race-time article published 2026-12-01T17:22:38.945Z, https://www.formula1.com/en/latest/article/what-time-is-the-formula-1-2026-abu-dhabi-grand-prix-and-how-can-i-watch-it.auMfAZ07FZ6PXx40pSlS7 ; Sky Sports Abu Dhabi GP page crawled 2026-12-06 01:12 UTC, https://www.skysports.com/f1/news/13620182/abu-dhabi-gp-will-isack-hadjar-convert-pole-position-into-maiden-formula-1-victory-at-yas-marina-circuit . Hadjar's pole is worded as the starting-grid state, not as a race result.
2. **India — police chiefs' conference final day; Modi in Madurai at 11:15 UTC in the timeline.** The image says Modi joins the closing day, then heads to Madurai. Source: PM India release for the 4–6 December visit, https://www.pmindia.gov.in/en/news_updates/pm-to-visit-andhra-pradesh-and-tamil-nadu-from-4-6-december/ . The Tirupati conference runs 4–6 December, so 6 December is its final day; the Madurai temple visit is scheduled for 6 December around 16:45 IST.
3. **Markets — Bitcoin near $43,000.** The image says about $43k at 01:07 UTC, down on the day. Source: Finnhub BTC page, https://finnhub.io/?q=%22BTC%22 , latest price as of 2026-12-06 01:07:53 UTC = 43,035.39 USDT, day change −2.347%. The earlier break below $50k is not presented as a 6 December event.
4. **Finland — Independence Day in Helsinki.** The image shows the torchlight procession and presidential reception as the day's headline fixtures. Sources: Helsinki Police Independence Day parade-routes release published 2026-12-02 and updated 2026-12-04, https://poliisi.fi/en/-/independence-day-parade-routes-in-helsinki-1 ; Daily Northern reception report, https://www.dailynorthern.com/41786/finlands-independence-day-reception-will-welcome-1700-guests/ .
5. **Chess — World Championship Game 10 at 14:00 UTC.** The image says Sindarov leads 5½–3½ and Gukesh has White in Game 10 and needs a win. Source: Chess.com Game 10 preview published 2026-12-05T06:00:00-08:00, https://www.chess.com/news/view/2026-fide-world-chess-championship-game-10-1 . The score is the state after nine games; Game 10 is worded as today's fixture.
6. **NFL — 12 games on the Sunday slate.** The image names Bills at Patriots and Texans at Steelers as headline fixtures. Source: NFL schedules page updated 5 December 2026, https://www.nflschedules.com/ . These are shown as Sunday fixtures, not results.

Timeline conversions shown in UTC: Madurai 16:45 IST = 11:15 UTC; Abu Dhabi 17:00 local = 13:00 UTC; Geneva chess 15:00 CET = 14:00 UTC; NFL Sunday kickoffs begin 18:00 UTC.

## Near-miss items excluded after date checks

- **Fort Hood execution** — carried out on 5 December 2026, not 6 December. Source: https://www.army.mil/article/297291/army_carries_out_lawful_sentence_of_condemned_prisoner_nidal_hasan .
- **Reko Diq mine attack** — dated 4–5 December 2026 and concluded Saturday 5 December. Source: https://en.wikipedia.org/wiki/Reko_Diq_Mine_attack .
- **China Fujian tunnel truck fire** — Friday night 4 December, reported Saturday; excluded as a pre-6-December event.
- **U.S. F-16 down near the Strait of Hormuz** — 4 December; excluded.
- **Sarov nuclear centre fire** — Thursday 3 December; excluded.
- **SpaceX/Eutelsat OneWeb 21 launch** — several sources targeted 6 December, but the Ventura County Star update says it was rescheduled to Monday 7 December, so it is not an established 6 December fixture. Source: https://www.vcstar.com/story/news/local/california/2026/12/04/where-watch-spacex-rocket-launch-satellites-california-today/93082136007/ .

## Design

A 1024×1024 Sunday broadsheet: masthead naming “Sunday 6 December 2026” with compile time 01:12 UTC; a navy Formula 1 lead panel with chequered-flag motif; a UTC timeline strip; three cards for India, markets and Finland; a bottom row for chess and the NFL; and a footer stating that Sunday fixtures are shown as fixtures. The first render had clipped text in the lead, cards and bottom row; only those units were fixed by shortening copy and adjusting panel heights. The final image was inspected at full size and at 300×300: date, lead headline and card headlines remain readable, with no overlapping, clipped or garbled text.

Saved inspection files: `screenshots/full.png` and `screenshots/thumb-300.png`.

## Evidence

- Image: `assets/entry.png`, PNG, 1024×1024, 126,801 bytes, sha256 `393bb774b2766ff92f4a2229b0d78a103f78b0e20dcbf1ef2ec173518504de0b`.
- Determinism: two runs of `main.py` to separate output directories were byte-identical (`cmp` clean); `assets/entry.png` and both outputs share the sha256 above.
- Format check: Pillow `verify()` passed for the asset and both outputs; dimensions and byte size are inside the gate.
- GitHub repo: https://github.com/Mahgal/news-image-20261206 (public; created 2026-12-06T03:43:33Z, after the opening; default branch `main`; About homepage set; topics include `makefun`).
- Entry-code commit before this documentation file: `68d2068e978de3612d11f9509ccfae60a8c61bcf`, read back from GitHub as the same SHA. The final HEAD is the commit that adds this `BUILD.md`; it is pushed and read back separately in the parent handoff.
- Kit check on the entry-code commit: `competition_open`, `snapshot`, `license_osi` and `entrypoint` pass; the only failed check is `transcripts_present` (“no transcripts were uploaded”), which remains open for the parent bundle step. Repo-public/owner/created-after-open/commit-in-repo checks are submission-phase checks in the local run.

## Session record

Build session: `c747e7d4-01be-45ad-821d-f825f73cb275`. Parent/requester: `50493546-26f8-4b59-9032-29ec638caf2d`. No submission, bundle, wallet action, paid service, new account, or private-key use was performed by this build session.
