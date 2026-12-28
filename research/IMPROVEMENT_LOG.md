# Improvement log

Dated findings from each review, newest first. "Nothing new" is a valid entry.

## 2026-12-28: weekly review (Dec 21-27; games Dec 21-23 only)

- **Main 70-41, +17.29u staked (+23.14u flat), line move +1.31** (backtest +0.95; last week +1.35). Spreads 29-18
  (+4.09u staked, +8.58u flat), totals 41-23 (64.1%, +13.20u staked, +14.55u flat). Band B 11-8 (+0.92u, move +0.89).
  No D-I games Dec 24-27 (Dec 27's four games were all D-I vs non-D-I). Season per the bet log: 930-750-8, +94.62u
  flat, +98.48u staked.
- **Most notable: totals at edge 3-4 are now in profit for the season.** They went 26-13 this week (+8.47u, move
  +1.44); season 53.2%, +5.21u on 556 (last week 52.2%, -3.26u on 517). Edge 4+ went 15-10 (+4.74u, move +1.88);
  season 59.6%, +80.16u on 374. The gap that lead #13 is about still holds (4+ carries the profit and the bigger line
  move), but 3-4 is no longer a losing band. Lead #13 updated; no change proposed.
- **All games vs the close (128):** totals miss 12.58 vs close 12.66 (gap -0.08; backtest +0.68, last week -0.03);
  margins 8.11 vs 8.05 (gap +0.06; backtest +0.18). Fourth week of five at or near zero. Games finished 0.36 points
  under the closing total.
- **Outside the backtest range** (spread segment rows include band B's 19 plays):
  - Spread favorites 51.9% (27 plays, -1.23u); underdogs 66.7% (39, +6.24u). Season favorites 53.4% on 436, underdogs
    54.3% on 667. One week.
  - Spread edge 4+ 1-3 (-2.63u). Season 50.8%, -4.93u on 118 with line move +2.17, the largest move of any spread
    band: the band with the best closing-line read has the worst record. Same pattern as lead #10; no new lead.
  - theScore Bet 18-21 (-4.30u, move +1.31), the most-used book this week; season 52.8%, +8.07u on 426.
  - Spreads under 7 points 10-7 (+1.54u); season 50.7%, -12.02u on 416 (lead #8).
- **Inside range:** Overs 65.9% on 41, Unders 60.9% on 23; plays posted 18+ hours before tip 61.5% on 104 (+12.39u).
  Plays posted 6-18 hours 8-5 (+0.35u; season 48.8%, -15.14u on 256, lead #9). BetMGM 9-4 (+2.65u; season 46.4%,
  -17.63u on 140, lead #12). Plays posted under 6 hours 7-2 (+4.25u).
- **Ops:** the morning shadow fell back on all 264 decisions again (no Barttorvik daily file). The season reads that
  depend on git history (early-plays read, crew backtest) were understated last week on a shallow clone; corrected
  Dec 28 (audit/OPERATIONS.md). The review's season line (911-738, +93.20u) again leaves out the 31 Nov 1-2 plays;
  the week matches the bet log exactly.
- **New leads:** none; #12 and #13 updated.

## 2026-12-21: weekly review (Dec 14-20)

- **Main 82-70-1, +3.75u staked (+4.58u flat), line move +1.35** (backtest +0.95; last week +1.28). Spreads 42-38-1
  (+1.12u staked, -0.01u flat), totals 40-32 (55.6%, +2.62u staked). Band B 24-18 (+1.85u, move +0.79). Season per the
  bet log: 860-709-8, +71.48u flat, +81.19u staked.
- **Most notable: spread stakes have been smallest when spreads were winning.** Bet log, season main spreads 688
  graded: +17.69u flat but +4.04u staked. By period: to Nov 8 72-72 (-6.97u flat, -4.92u staked, average stake
  0.69u); Nov 9-29 167-141 (+8.59u flat, -4.35u staked, average 0.46u); Nov 30-Dec 20 131-102 (+16.07u flat,
  +13.31u staked, average 0.88u). By stake: plays at 0.5u or less went 55.4% on 276 (+16.44u flat, +2.58u staked);
  0.5-1u 52.9% on 346 (+1.34u flat); over 1u 52 plays at 50.0% (-1.37u flat). Pinnacle CLV rises with stake (+3.58%,
  +4.01%, +7.11%), so the sizing tracks the closing line but results have not. This is the stake shutoff lead (#10) in
  units; evidence added there. No change proposed.
- **All games vs the close (241):** totals miss 13.56 vs close 13.59 (gap -0.03; backtest +0.68, last week +0.14);
  margins 10.21 vs 10.20 (gap +0.01; backtest +0.18). Third week of four at or near zero. Games finished +1.59 points
  over the closing total.
- **Outside the backtest range** (spread segment rows in the review include band B's 42 plays):
  - Spreads under 7 points 48.2% (56 plays, -2.99u); season 50.4%, -13.56u on 399 (lead #8). Underdogs 50.7% (73).
  - Totals edge 4+ 9-10 (47.4%, -1.88u, move +1.53), a second weak week; season 59.6%, +75.42u on 349. Edge 3-4 went
    31-22 (+4.51u); season 52.2%, -3.26u on 517. Lead #13 updated.
  - Plays posted under 6 hours before tip 4-6 (-3.41u, move +0.15). Small sample.
  - DraftKings 8-12 (-3.72u, move +1.20; season 53.8%, +10.47u on 359). BetMGM 7-2 (+3.03u; season still 44.1%,
    -20.28u on 127, lead #12).
- **Inside range:** spread favorites 59.2% (49); Overs 56.0%, Unders 54.5%; plays posted 18+ hours before tip 56.9%
  on 167 (+10.45u). Plays posted 6-18 hours went 7-5 (+1.80u; season 48.1%, -15.49u on 243, lead #9).
- **Ops:** the morning shadow fell back on all 504 decisions (no Barttorvik daily file; Dec 15 box scores a day late).
  Reconciliation: the review's season line (841-697, +75.91u) comes from tracker.load("v1"), which leaves out 31 main
  plays from Nov 1-2 (19-12, +5.28u); the week matches the bet log exactly. The bet log is the official record.
- **New leads:** none; #10 and #13 updated.

## 2026-12-14: weekly review (Dec 7-13)

- **Main 71-82, -25.88u staked, line move +1.28** (backtest +0.95; last week +1.73), the worst week of the season.
  Spreads 35-33 (51.5%, -1.14u), totals 36-49 (42.4%, -24.74u). Band B 13-19 (-3.61u, move +0.80).
- **Most notable: the totals loss was results, not prices.** Edge 4+ totals, the segment that carries the season, went
  10-21 (-20.48u) with line move +1.27; season edge 4+ is still 60.3%, +77.30u on 330. Both sides lost (Overs 41.9%,
  -16.28u; Unders 43.5%, -8.46u), and all 239 games finished +0.27 points over the closing total on average, so there
  is no sign of a scoring shift against the model. Recap check for Dec 7-13 main totals: Pinnacle CLV +1.18% on 85.
  Lead #13 updated; no change proposed from one week.
- **All games vs the close (239):** totals miss 13.68 vs close 13.54 (gap +0.14; backtest +0.68, last week -0.01);
  margins 8.92 vs 8.86 (gap +0.06; backtest +0.18). In line.
- **Outside the backtest range:**
  - Spread underdogs 44.9% (69 plays, -5.12u; backtest 56.4%), mostly big lines: 15+ 42.9% (35 plays), 7-14.5 40.9%
    (22). Season 15+ is still 56.3%, +12.14u on 375. Spreads under 7 went 55.8% (+1.60u) but stay 50.7%, -10.56u on
    343 for the season (lead #8).
  - Plays posted 6-18 hours before tip 10-18 (35.7%, -5.64u, move +0.71); season 47.6%, -17.29u on 231 (lead #9).
  - BetMGM 12-22 (-13.55u, move +1.06); season 49-69, -23.31u on 118, now the largest losing book. BetRivers 8-4
    this week (season 42.5%, -7.86u on 73). Lead #12 updated.
- **Inside range:** spread favorites 54.8% (17-14); season totals Unders 58.6% vs Overs 52.0% (lead #7).
- **Ops:** the morning shadow fell back on all 486 decisions this week: no Barttorvik daily file has reached the runners
  since Nov 29 (the card used live ratings as designed; the run log does not say why; logging fix awaiting Chad).
  Live injury source switched from ESPN to RotoWire on Dec 10 (Chad's approval).
- **New leads:** none beyond the updates to #12 and #13.

## 2026-12-07: weekly review (Nov 30-Dec 6)

- **Main 131-88, +30.63u, line move +1.73** (backtest +0.95; last week +1.60). Spreads 54-31 (63.5%, +13.33u),
  totals 77-57 (57.5%, +17.30u). Band B 24-22 (-0.23u, move +1.12).
- **Most notable: the model matched the closing line on all games.** 313 games: totals miss 12.41 vs close 12.42 (gap
  -0.01; backtest +0.68, last week +0.36); margins 8.92 vs 8.96 (gap -0.04; backtest +0.18, last week +0.21). One
  week, so a lead; if it holds into January the early-season gap to the close has closed faster than the backtest.
- **Neutral sites (lead #11) faded with the tournaments:** week neutral 8-5, CLV +0.36% (n 13) vs other games 123-83,
  +28.96u, CLV +4.37% (n 196). Season neutral 134-95-2, +4.56% (n 220) vs 573-462-4, +2.89% (n 994). Consistent with
  soft holiday-tournament lines; the read stays for Jan 15 with next season's November as the real test.
- **Inside or back in range:** spread favorites 63.3% (31-18; season 52.6% vs backtest 56.2%), underdogs 57.3%;
  spreads under 7 points 54.9% (51 plays; season still 50.0%, -12.16u on 300, lead #8); plays posted under 6 hours
  before tip 69.2% (18-8).
- **Outside the backtest range:**
  - Totals split again: Unders 64.0% (32-18, +13.11u, move +2.00), Overs 53.6% (45-39, +4.18u). Season Unders 59.6%
    (+70.52u) vs Overs 53.7% (+23.75u); four of five weeks favored Unders. Lead #7 notes this is a market effect.
  - Plays posted 6-18 hours before tip 12-12 (-2.42u, move +1.31); season 49.3%, -11.65u on 203 (lead #9).
  - Spread edge 2-2.5 (band B) 52.2%, -0.23u; total edge 3-4 55.7% this week but 52.0%, -3.51u on the season, while
    edge 4+ totals are 63.2%, +97.78u on 299. All of the season's totals profit is in edge 4+.
  - BetMGM 6-9 again (season 44.0%, -9.76u on 84); BetRivers 11-7 this week (season 37.7%, -10.40u on 61). Lead #12.
- **Ops:** no Barttorvik daily file after Nov 29 reached the runners; the card used Barttorvik's live ratings every
  day as designed, and the morning shadow fell back Dec 1-6 (health line, Dec 7).

## 2026-11-30: weekly review (Nov 23-29)

- **Main 163-121, +24.13u staked (+25.75u flat), line move +1.60** (backtest +0.95; last week +1.78), the best week of
  the season on units. Band B 33-33 (-1.67u, move +1.09).
- **Most notable: neutral-site games.** Week: neutral 83-46-1, +28.85u flat, Pinnacle CLV +6.29% vs other games
  80-75, -3.10u, +1.40%. Season: neutral 126-90-2, CLV +4.82% (n 207) vs 450-379-4, +2.52% (n 798). Holiday
  tournaments carried the week. E2's neutral-site totals term failed, so this looks like soft early lines, not a
  missing model input. New backlog lead #11.
- **Outside the backtest range:**
  - Spread favorites 50.9% (27-26) for a third week; season 50.7% vs backtest 56.2%. Underdogs 57.6%.
  - Totals flipped again: Unders 65.4% (+26.44u, move +2.70), Overs 49.5% (-6.91u, move +0.75).
  - Plays posted under 6 hours before tip 9-14 (39.1%, -6.99u, move +0.07); 6-18 hours recovered to 62.7% (season
    still 49.2%, lead #9).
  - Books: BetMGM 9-14 and BetRivers 5-11 this week. Season main plays at BetRivers 10-24 and BetMGM 28-34; their
    mean Pinnacle CLV is positive (+1.05, +1.24) but only 47% and 39% of plays beat the close, vs 53% overall. New
    backlog lead #12.
  - Spreads 7-14.5 points 65.1% (28-15); under 7 still weak on the season (49.0%, -13.75u, lead #8).
- **All games vs the close (284):** totals gap +0.36 (backtest +0.68); margins +0.21 (backtest +0.18). In line.
- **Ops:** Loyola Chicago had no lines on Nov 29 morning (Odds API name "Loyola (Chi) Ramblers"); alias added, MODEL_FREEZE
  entry. 2 plays on Nov 25 without a primary close (books pulled the lines before the close window).

## 2026-11-24: sharp-market shadow forward read (does not pass)

- Flagged (sharp line up, model 2+ off it): 321 plays, 189-131-1, +41.71u flat, Pinnacle CLV +2.58%, 53% beat the
  close. Not flagged: 106, 46-58-2, -16.58u, CLV +8.01%, 68%. Conditions 1 (flagged CLV below 0) and 3 (flagged worse
  per play) fail; condition 2 (CLV gap of 3+ points) holds. Keep shadowing to Dec 15. research/sharp_shadow/REPORT.md.
- **Correction:** the Nov 10 back-read (flagged CLV -3.6%) overstated the case; on the forward sample flagged plays
  beat the close on average.

## 2026-11-23: weekly review (Nov 16-22)

- **Main 121-100, +16.68u staked (+10.22u flat), line move +1.78** (backtest +0.95; last week +1.38), the best week
  yet on line move. Band B 27-22 (+1.20u, move +1.21).
- **Outside the backtest range:**
  - **Plays posted 6-18 hours before tip: 9-24 (27.3%), -10.44u.** Third week in a row this window is the weak one
    (Nov 9-15 32.5%; season through Nov 15 48.3%). The Nov 16 timing study ties late plays to model-input changes
    after the open. New backlog lead #9.
  - Spread favorites 46.2% (18-21) for a second week; underdogs 57.7% (60-44).
  - Totals edge 3-4: 48.0% (-6.12u) vs 4+ 65.4% (+26.99u); season 3-4 is about 50% and 4+ about 67%. The Nov 16 CLV
    split (3-3.5 +1.18, 3.5-4 +1.36, 4+ +1.48) does not show the 3-4 band as clearly worse on the close.
  - Totals flipped: Overs 61.6% (+23.60u), Unders 46.3% (-2.72u), the reverse of last week.
  - BetRivers 3-9 (move +1.00), small sample.
- **Recovered:** spreads 54.3% (was 49.5%); spreads under 7 points 50.0% (was 43.1%).
- **All games vs the close (268):** totals gap +0.37 (backtest +0.68); margins +0.17 (backtest +0.18). In line.
- **Stake shutoff:** spread stakes have fallen to 0.03-0.36u (Sunday 0.04u) while spreads since the Nov 9 model change
  have Pinnacle CLV +4.35% (61% beat the close) on a 100-92 record. The shutoff reads win rate, not CLV. Backlog #10.

## 2026-11-16: weekly review (Nov 9-15)

- **Main 142-113, +28.41u staked (+16.25u flat), line move +1.38** (backtest +0.95; last week +1.18). Band B 28-32
  (-3.36u, move +0.50) this week; 71-59 season.
- **Outside the backtest range:**
  - Spreads 49.5% for a second week (backtest 56.3%) even with line move +1.32: the numbers are good, results are not.
    Favorites 43.8% (-8.30u, move +1.05); underdogs 52.1%.
  - **Spreads under 7 points:** 43.1% this week, 45.2% season (104 plays, -10.40u) with the lowest line move of any
    spread size (+0.69 season vs +1.22 at 15+). Second week below range. New lead (backlog #8).
  - Totals 60.3%; Unders 68.9% (+36.81u) vs Overs 46.4%. Totals edge 4+ 70.0% vs 3-4 51.3% (season 67.9% vs 49.7%).
  - Posted 6-18 hours before tip: 32.5% (move +0.44) this week; season 48.3%, move +0.32. Same lag pattern as last week
    (plays that waited on a model input; Nov 16 timing study).
  - BetRivers 3-8 and BetMGM 4-6: small samples, line move low; watch only.
- **All games vs the close (295):** totals model miss 12.84 vs close 12.95 (gap -0.11; backtest +0.68): the totals model
  beat the closing total this week. Margins 9.38 vs 9.11 (gap +0.27; backtest +0.18), slightly worse than backtest.
- **Changed since last week:** spread underdogs recovered (52.1%, was 50.0%); Unders flipped from 50.0% to 68.9%.

## 2026-11-09: weekly review (Nov 2-8)

- **Main 130-123, -2.72u (flat-unit staked), line move +1.18** (backtest +0.95). Band B 43-27.
- **Outside the backtest range:** spreads 49.6% (backtest 56.3%); spread underdogs 50.0% with line move only +0.34
  (favorites 56.5%, +1.61; backtest dogs 56.4%); spreads under 7 points 47.2%; Unders 50.0% (Overs 61.8%); totals at
  edge 3-4 48.1% vs 4+ 64.3%; plays posted under 18 hours before tip moved only +0.22/+0.25 our way (18h+ +1.39).
- **All games vs the close:** totals gap +0.57 (backtest +0.68), margins +0.17 (+0.18): in line with the backtest.
- **New lead:** when a sharper market (Novig, Pinnacle) was already up and our number still beat it, the plays lost
  (Novig: 22-31, Pinnacle CLV -2.15%, 36% beat the close; Pinnacle: CLV -2.5 to -5.0%). research/pinnacle_agree.
- **Shipped this week (MODEL_FREEZE.md):** blowout correction; roster-based spreads; totals recency weights; stakes by
  edge; spread shutoff restarted with the new spread model; 41 team names matched across the feeds.

## 2026-11-06: duplicate alerts fixed; one-game check; absence values

- Duplicate alerts (4 plays this season): a queued card run checked out its trigger commit, not the branch tip. Fixed.
- One-game rosters are not why the 2026-27 replay shifted mismatches (gap -0.27 vs 1.5 threshold). The replay used
  the current model's stage-2 weights; the blend's own weights offset most of the shift. A fair live test needs the
  blend's own stage 2.
- Absences by learned values: margin miss slightly lower, opener spreads slightly lower. No proposal.

## 2026-11-06: roster prior v4 (different fits)

- F2 (learned box rates + v3 features) chosen on 2016-21, confirmed on 2022-26 (0.826 vs 0.816).
- Full model: the F2 blend improved early margins and recent opener results but missed its rule by 0.005 in early
  totals. No live change; proposed a live shadow.

## 2026-11-06: roster prior v3 (xRAPM-style)

- Learned box weights predict held-out 2026 lineup impact 0.53 vs Game Score 0.38.
- Team priors: correlation 0.812 -> 0.817 (gate needed 0.822): stopped. 2025-26: 0.836 vs KenPom/Barttorvik 0.841.
- Box-anchored lineup ratings added nothing. New lead: absences valued by learned weights (backlog 1b).

## 2026-11-05: totals scoring level; weekly review set up

- Totals: no historical scoring-level bias (within 0.1 point all season). Recent-miss correction cut misses by 0.01
  but cost 0.35-0.70 points of opener totals win %; smooth environment no better. No proposal.
- Weekly review: `python -m research.weekly_review`, scheduled Mondays 1:17 pm ET (first Nov 9).

## 2026-11-05: roster-based preseason ratings (v2)

- Development, transfer level and lineup values: correlation 0.805 -> 0.812, RMSE 5.00 -> 4.92. Gate needed +0.010
  or -0.10: stopped. Larger gain in 2024-26 (0.810 -> 0.823), noted after the result. Missing piece: recruits.

## 2026-11-05: roster-based preseason ratings (v1)

- Step 1: roster prior correlation with final ratings 0.805 (KenPom/Barttorvik 0.830, last season 0.754).
- Step 2: replacing the outside numbers, early margin miss 9.49 (base 9.17, last season only 9.77); opener spreads
  55.0/54.7% (base 57.5/57.7%). Blending did not beat base under the rule. No proposal; v2 ideas in the backlog.

## 2026-11-05: speed to the opener

- Alerts arrive a median 4.7 min after a book posts (10-min polling), plus 30 s processing; 77% in the first run
  that shows the number.
- Alerted numbers: 97% still up at 10 min, 88% at 30 min, 82% at 1 hour, 63% at 4 hours, 38% near tip. Noon-11 pm
  alerts decay fastest. Execution, not polling, is where the edge leaks. Placement times are not recorded yet.

## 2026-11-05 (live Nov 1-4)

- **All games:** model total miss 13.31 vs closing line 12.96; margin 10.18 vs 10.08. The gap to the close is
  smaller than in past opening weeks (0.35 vs about 0.7 on totals).
- **Plays:** official 62-47, +9.33u. Plays posted the night before beat the close by +1.86 (backtest about +1.0).
- **Underdog spreads 15-21, favorites 34-23.** Backtested (research/early_dogs): no rule would have screened them;
  likely variance. Correction: our own ratings agreed with every underdog play.
- **Same-game pairs:** nearly independent (research/correlated_pairs). Correction to the claim that favorite +
  Under pairs hedge.
- **Late-posted plays:** 14-7; they can't be judged by line movement. Added to the backlog.

## 2026-11-06: Pinnacle CLV audit (Chad: "are you sure you're measuring Pinnacle CLV correct")

- **Close:** every play matched its own game; the quote used is a median 7 min before the real jump ball. Pinnacle's
  close vs the books' median close: mean +0.05 points; 1 of 124 plays differs by 1.5 or more.
- **In-game quotes:** 16 backfilled plays used a quote stamped after the real tip, because the feed's start ran up to
  8 min late. Each was identical to the last pregame quote, so the numbers did not change. The window now ends at the
  earlier of the feed start and the actual tip (lines/tipoffs.csv).
- **Points to percent:** one sd of 11.19 for every spread overvalued points on big spreads. In 2020-2026 closes,
  2 extra points are worth 3.7% a point on spreads under 20, 2.7% on spreads of 20 or more and 2.4% on totals
  (`python -m cbb.clv_pinnacle --calibrate`). The sds are now 10.8 / 14.7 / 16.5.
- **Correction:** official plays' Pinnacle CLV goes from +5.21% to **+4.47%** (beat the no-vig close 61.8% -> 59.3%;
  points unchanged at +1.71). Expected units from CLV: +4.94 vs +11.33 actual. Totals +2.46 expected vs +11.98
  actual; spreads +2.49 vs -0.65.
- **Correction to my own chat claim:** a first check (window density) said totals and small spreads were also
  overvalued. Half-point lines skewed that method. Only big spreads were.
- **Published post:** the Nov 5 recap posted on X said "18 of 30 beat Pinnacle's no-vig close"; on the corrected
  measure it is 17 of 30.

## 2026-11-07: Friday 20-33-1 (-11.0u) and Unders in big mismatches

- Friday: Pinnacle CLV -3.6% (35% beat the no-vig close), points vs Pinnacle +0.02; expected -1.7u, actual -11.0u.
  Unders 11-17-1 with totals landing exactly on our number on average.
- Tested whether Unders lose in big mismatches (research/blowout_unders): no. 15+ spread Unders won 61.2% (2015-17)
  and 57.0% (2024-26) at openers. Lead added to the backlog: the model's total runs 1.4-2.3 points low at 20+.

## 2026-11-07: shadows

- Shadow records through Nov 6 (1u flat, Pinnacle CLV): live v1 official 101-92-2 / +3.1%; ridge-1,000 124-102-3,
  +9.8u / +1.9% (its paired v1 +6.3u / +1.9%); v2 lineup 90-88, -8.1u / +2.3%; E2 89-85-3, -3.7u / -2.1%; roster
  prior (from Nov 5) 20-33-1 / -1.4%.
- E2 retired (Chad). New ridge-1,000 shadow r1000b = ridge-1,000 + blowout term (research/r1000w, variant 2 passed;
  variant 1, recency weights, failed on opener spreads).

## 2026-11-09: model changes (Chad: "improve the damn model")

- Live: stakes by edge; roster-based spreads (R3v4; first active run 14:46 UTC after scikit-learn was added); totals
  weights with recency; 28 more team names matched.
- Tested, not adopted: margin stretch, crew pass, Pinnacle gate (read only), faster or slower prior (6 games stays).
- Decision measure Chad agreed to watch: Pinnacle CLV by Dec 15.

## 2026-11-10: Monday Nov 9, and the sharp-market shadow

- Monday Nov 9, main plays: 18-13, +3.46u flat (+4.72u staked). Totals 13-5 (+6.91u), spreads 5-8 (-3.45u).
  Pinnacle CLV +2.65% (55% beat the no-vig close). Band B 4-6 (-2.37u flat).
- Season, main plays through Nov 9: 168-148-2, +5.01u flat (+8.19u staked), Pinnacle CLV +1.55% (51% beat).
- Chad chose to shadow the sharp-market gate (not live). Built cbb/shadow_sharp.py; plan in research/sharp_shadow.
- **Correction:** Novig's feed includes empty exchange quotes at fake lines (prices around -9900). The Nov 9 step-1
  Novig numbers (22-31) used them. Clean read: flagged 30-38, -10.2u, CLV -3.6%; unflagged 138-110, +15.2u, CLV
  +3.0%. Forward read Nov 24.

## 2026-11-12: card run frequency (scheduled check-in Chad asked for)

- Plays the opener rule stopped (research/linemove/signals.csv, Nov 2-12): 243 main signals. Only 4 had the edge at the
  book's opener, all first seen 166+ minutes after the open with the line unmoved, so none was lost to run speed. The
  other 239 qualified only after the line moved; faster runs would not have made them plays.
- Lines after an alert (audit/forward_eval delay windows): 5-10 minutes later the original book still had the same
  number at the same or better price for 162 of 177 spreads and 171 of 185 totals (about 92%). Going from 10 to 5
  minutes cuts the average wait by about 2.5 minutes, so it would save a better number on only a few percent of plays.
- Main plays matched to lines/openers.csv: 130 of 208 were logged within 10 minutes of the card first seeing that
  book's opener. first_seen is recorded by the card itself, so this file cannot show when a book really posted.
- Cost: about 13,000 credits a month (daytime 10 to 5 minutes) and about 2,900 (overnight 30 to 10 minutes).
- Read: no measurable gain for the credits. Recommend no change; it changes signal timing, so it is Chad's call.

## 2026-11-16: bet timing study and totals reads (two weeks of live data)

- Books post openers at a median 4-6 PM ET, 19-26 hours before tip. The median opener-to-close spread move is 0% done
  at 1-4 hours after posting, 25% at 8 and 67% at 12, so 10-minute card runs are fast enough.
- 348 of 531 plays were logged within 10 minutes of the book posting (primary-close CLV +1.67 pts, 66% positive);
  plays logged 1+ hours after posting (148) were weak (CLV -0.14 to +0.65, 30-36% positive). Those waited on model
  inputs, not polling (Nov 12 speed read).
- Totals by edge: 3-3.5 116 plays, 64-50-2, +8.36u flat, CLV +1.18; 3.5-4 59, 25-34, -11.08u, +1.36; 4+ 114, 77-37,
  +34.00u, +1.48. 3-3.5 is not clearly below 3.5-4 on CLV: no cutoff proposal.
- Opening-week totals (Nov 1-7): 127 plays, +11.16u, CLV +1.23 (backtest +0.97 to +1.12): keep. Days 8-15: 162 plays,
  +20.12u, CLV +1.41; unders 100 of 162.
