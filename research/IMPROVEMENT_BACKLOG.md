# Improvement backlog

Ranked by expected gain and how soon it can be tested. Update after every weekly review. Closed items stay at the
bottom with their verdict, so nothing is retested by accident.

Last updated Dec 14, 2026 (weekly review).

## Open

| # | Idea | Evidence so far | First step |
|---|---|---|---|
| 0 | **Sharp market already up and disagreeing** | Forward read Nov 24 (research/sharp_shadow/REPORT.md): flagged 321 plays, 189-131-1, +41.71u, Pinnacle CLV +2.58%; not flagged 106, 46-58-2, -16.58u, CLV +8.01%. Fails conditions 1 and 3 | Keep shadowing; re-read Dec 15 with the same conditions; close if flagged CLV is still above 0 |
| 1b | **Absences valued by learned player weights** | Tested Nov 6 (research/absence_values): margin miss 8.7699 -> 8.7666 (top-10% absences -0.023) but opener spreads -0.17/-0.19; does not pass | Closed unless a new absence source (injury reports before tip) appears |
| 2 | **Speed to the opener** | Measured Nov 5 (research/speed/LIVE_REPORT.md): alerts ~5 min after a book posts; 97% of numbers last 10 min, 88% 30 min, 63% 4 hours; afternoon/evening alerts decay fastest. Polling is not the bottleneck; placing the bet is. No placement times recorded (accepted.csv empty). | Record real fills (Placed button or Pikkit export); then decide on a 3-5 min opener cadence |
| 3 | **Opening-day scoring level** (stage-1 intercept shrunk toward last season) | Ready: live opening week 15.9 -> 13.5, history unchanged (own_ratings Study A) | Proposal to Chad for next season's opener |
| 4 | **Late-posted plays** (crew posted, injury, line move after the open) | 14-7 live but no line-move check possible (posted too close to tip) | Grade late plays against the close at our book and against Novig; read at Jan 15 |
| 5 | **Early underdogs where Barttorvik agrees and KenPom doesn't** | ~42% on 50 historical plays; found after the fact (early_dogs) | Pre-register on 2027 live plays; read at Jan 15 |
| 6 | **Novig as a sharp reference** | Novig prices logged since Oct 30 (lines/novig_log.csv) | Does Novig's price at our alert predict the close better than the books do? Jan 15 read |
| 7 | **Totals in November** | Scoring-level tracking tested Nov 5 (research/totals_level): no historical level bias; recent-miss correction and a smooth environment both hurt opener totals. Live under-the-close run is a market effect. | Watch only; next totals idea must be game-specific (lineups, pace matchups at the opener) |
| 8 | **Spreads under 7 points** | Live season 104 plays, 45.2%, -10.40u, line move +0.69 (15+: 187 plays, 55.1%, +1.22). Two weeks below range. Dec 7: season 300 plays, 50.0%, -12.16u (week 54.9% on 51). Small sample: a lead, not a conclusion | Pre-register a backtest: opener spreads under 7 by edge band, 2015-17 and 2024-26; does a higher edge bar for small spreads hold up? Plan before results |
| 9 | **Plays posted 6-18 hours before tip** | Three weeks weak: Nov 9-15 32.5%, Nov 16-22 27.3% (9-24, -10.44u). Nov 16 timing study: plays logged 1+ hours after the book posted had CLV -0.14 to +0.65 vs +1.67 within 10 minutes; these waited on a model input change | Pre-register a check: CLV and record of plays that first qualified after an input change (Barttorvik/KenPom update, injury, crew) vs at the open; does a minimum edge bump for late plays hold up in the 2024-26 backtest? |
| 10 | **Stake shutoff reads win rate, not CLV** | Spreads since Nov 9: 100-92, -1.88u flat, Pinnacle CLV +4.35%, 61% beat the close; stakes fell to 0.03-0.36u. A results-based shutoff cuts stakes on variance when the closing-line edge is strong | Backtest a CLV-based shutoff (cap only when trailing CLV < 0) vs the win-rate posterior on 2024-26 openers; proposal to Chad (live staking change) |
| 11 | **Neutral-site games (holiday tournaments)** | Nov 30: season main plays on neutral-site games 126-90-2, +23.93u flat, Pinnacle CLV +4.82% (median +4.66, n 207) vs non-neutral 450-379-4, +29.83u, +2.52% (n 798). Week of Nov 23-29: neutral 83-46-1, +28.85u, CLV +6.29% vs non-neutral 80-75, -3.10u, +1.40%. E2's neutral-site totals term failed (MAE worse), so the edge is in the market's early lines, not a missing model term. Lead, not a conclusion: mostly one tournament week. Dec 7: the edge faded with the tournaments (week neutral 8-5, CLV +0.36% on 13 vs other games +4.37% on 196; season neutral +4.56% on 220 vs +2.89% on 994) | Pre-register a check: CLV and record of opener plays on neutral-site vs other games in the 2024-26 backtest and live to Jan 15, by market and hours before tip; if it holds, propose a lower edge bar or earlier posting for neutral-site games |
| 12 | **Plays at BetMGM and BetRivers** | Season main plays: BetRivers 10-24, BetMGM 28-34; mean Pinnacle CLV positive (+1.05, +1.24) but only 47% / 39% beat the close vs 53% overall. Small samples; these books are chosen only when they post the best price, so a lead, not a conclusion. Dec 7: season BetMGM 37-47 (44.0%, -9.76u), BetRivers 23-38 (37.7%, -10.40u) per the weekly review. Dec 14: BetMGM 12-22 this week (-13.55u, line move +1.06); season BetMGM 49-69 (41.5%, -23.31u on 118), BetRivers 31-42 (42.5%, -7.86u on 73, 8-4 this week). BetMGM is now the largest losing book while its line move stays positive | Pre-register a check: CLV, beat-close share and record by book of play, with the price gap to the next-best book; does requiring a bigger best-price gap at books with worse closing-line share hold up? Read at Jan 15 |
| 13 | **Totals edge 3-4 vs 4+** | Dec 7 weekly review: season main totals at edge 3-4 are 52.0%, -3.51u on 410 (line move +1.29); edge 4+ 63.2%, +97.78u on 299 (move +1.94). All of the season's totals profit is in edge 4+. Live season only; the backtest total win % is 57.5 overall. A lead, not a conclusion. Dec 14: edge 4+ went 10-21 this week (-20.48u, line move +1.27; season now 60.3%, +77.30u on 330); edge 3-4 26-28 (-4.25u; season 51.5%, -7.77u on 464). The gap narrowed on a losing week with positive line move, which is what variance looks like; the backtest check is still the test | Pre-register a check: opener totals by edge band (3-3.5, 3.5-4, 4-5, 5+) in the 2015-17 and 2024-26 backtests with CLV; does a 3.5 or 4 bar beat 3 out of sample? Proposal to Chad only if it holds (live selection change) |
| 14 | **Fuller injury report: match Covers names** | Dec 10: live source switched to RotoWire (Chad), but its free table shows only 5 players per pull. Covers returns the full report on 92% of pulls (128 players on Dec 10, with dates), but 0% of its players match ESPN athlete ids because it lists initials ("J. Davis-Fleming") | Logging-only fix: match Covers rows on team id + first initial + last name against the roster; check match rate (85%+ rule) and timing in shadow for a week; propose a switch to Covers to Chad (live input change) |

## Closed (verdicts)

| Idea | Verdict | Where |
|---|---|---|
| Roster-based preseason ratings (R3v4), spreads only | Shipped Nov 9 (Chad): opener spreads 57.63/58.28% vs 57.51/57.69%, early margin 9.150 vs 9.174; totals stay v1 | research/roster_prior, MODEL_FREEZE.md |
| Blowout correction (favorite under-projected in big mismatches) | Shipped Nov 7: 20+ errors down, opener win % held; watch live big-dog and Under CLV | research/blowout_fix |
| Skip Unders in big mismatches (15+ spread) | No: 61.2% / 57.0% at openers, close moves our way | research/blowout_unders |
| Absences valued by learned player weights | No: tiny margin gain, opener spreads slightly lower | research/absence_values |
| Totals scoring-level tracking (recent-miss correction, smooth environment) | No: hurts opener totals | research/totals_level |
| Trim stakes on same-game favorite + Over pairs | No: legs nearly independent | research/correlated_pairs |
| Early underdogs need our own rating to agree | Too few to tell (our ratings agree with nearly all) | research/early_dogs |
| Less KenPom / Barttorvik in stage 2 | No worse without Barttorvik; KenPom helps recent totals slightly | research/own_ratings |
| Player-impact values for absences | No net units at the close | research/player_impact |
| Team totals | Killed | research/team_totals |
| Moneylines | No edge | research/SUMMARY.md |
| Agreement and situation filters, overreaction, matchup totals features | Closed | research/SUMMARY.md |
