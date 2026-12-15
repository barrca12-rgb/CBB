# Injury-report study log

## 2026-12-15: early look (games through Dec 12), `python -m research.injury_reports.evaluate --read dec15`

J, cutoffs, regressions and thresholds as pre-registered in PLAN.md; none changed.

**Plumbing fix (Dec 15, before reading any slope as final):** `games()` took home and away scores from
`reports/cbb_<date>.csv`, but those files hold the last card run's snapshot, and 1,106 of the 1,706 card rows for
Nov 3-Dec 12 were still "pre" (493) or "in" progress (613), so most "results" were zero or partial scores. Final scores
now come from ESPN's completed D-I games (`data.season_games(2027)`, matched on game_id, oriented to the card's home
team). The first run's Q2/Q3 slopes (built on the wrong scores) are void and not reported; Q1 and Q4 never used those
scores and are unchanged. The fix also enforces the plan's D-I scope (0 games excluded by it).

### n at each step
- v1-priced D-I games Nov 3-Dec 12 (shadow_v2 games_latest): 1,706.
- Excluded, no verified tip (lines/tipoffs.csv): 561. Excluded, no final score: 0.
- Games scored: 1,145; with a closing spread: 1,071 (74 without a close are dropped from the close regressions).
- 2026-27 player box scores: 72,071 rows, 2,297 games, through Dec 13. Every game with a T-60 listing has box rows.

### By source (ESPN = the model's source until Dec 10; RotoWire = the source chosen by injury_sources from Dec 10)
| Source | Listings | T-60 listings in scored games | Games with J != 0 (T-60 / T-open) |
|---|---|---|---|
| ESPN (injuries/log.csv) | 0 (feed empty on every pull this season; file never created) | 0 | 0 / 0 |
| RotoWire (first_seen.csv) | 1,687 matched | 143 (138 questionable, 5 out) | 27 / 3 |
| Covers | 0 matched (no ESPN athlete id on its rows; backlog #14) | 0 | 0 / 0 |

### Q1, miss rate by status at T-60 (RotoWire; ESPN has no data)
- Out: 5/5 = 1.000, Wilson 95% [0.566, 1.000], guess 1.0. Fewer than 40 listings: keeps the guess.
- **Questionable: 98/138 = 0.710, Wilson 95% [0.630, 0.779], guess 0.4.** 40+ listings and the interval excludes the
  guess, so the plan's rule gives a proposal at the shrunk rate (98 + 20 x 0.4) / (138 + 20) = **0.671**.
- Doubtful, day-to-day, probable: no listings. They keep the guess.
- Caveat for Chad: RotoWire's free table shows only 5 players at a time, so these listings are not a random sample
  of all questionable players. The rule does not depend on that, but it is the reason to read Jan 15 again.

### Q2, size of the injury term (99.9% intervals, Haybittle-Peto; minimum 300 games with J != 0)
- Games with J != 0: 27 (RotoWire), below the 300 minimum. Descriptive only.
- (a) vs model: slope -21.696 (date-clustered SE 11.096), 99.9% [-58.202, +14.811], n 1,145. Includes 0: no proposal.
- (b) vs close: slope -26.710 (SE 11.196), 99.9% [-63.546, +10.126], n 1,071.
- T-open vs close (timing, secondary): slope +33.387 (SE 0.929), n 1,071, but only 3 games have J != 0 at T-open;
  not interpretable.
- Mean residuals, for scale: all games vs model -0.28, vs close -0.23; the 27 games with J != 0 vs model +0.85,
  vs close +1.47.
- ESPN and Covers: no games with J != 0, so no slope.

### Q3, totals (descriptive)
- RotoWire: slope +97.552 per unit of combined injury minutes (SE 56.571), 99.9% [-88.568, +283.671], n 1,145;
  27 games with nonzero injury minutes. All games' totals residual vs v1: -0.23. The sample cannot say anything
  yet; the historical proxy (games with absences score less) is the prior evidence.

### Q4, injury-moved plays (descriptive)
- 0. The live injury term was zero on every card until Dec 10 (ESPN empty), and on Dec 10-12 the two RotoWire
  listings that reached the card (Dez Lindsay, Kansas State; Javon Bennett) added 0 missing minutes (neither played
  the team's last game, or the share rounded to 0). No logged play crossed a threshold because of the injury term.
- For reference only: 32 main plays were logged on the 27 games where the study's RotoWire reconstruction gives
  J != 0; |J| there is at most 0.37 points.

### Result
- **Proposal (Q1): set P(miss | questionable) to 0.671 (from 0.4).** Needs Chad's approval, a MODEL_FREEZE entry and
  a Discord note. With RotoWire's 5-player cap the live effect is small.
- Q2: no proposal (n 27 of 300; interval includes 0). Q3, Q4: descriptive.
- Jan 15 decision read stays as planned (games through Jan 10, 95% intervals); Q2 will likely fall to Feb 15 for
  lack of games unless the source gets fuller (backlog #14, Covers name matching).
