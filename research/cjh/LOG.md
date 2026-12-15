# CJH reads log

## Nov 20, 2026: Read 2, opening-week injury cross-check (PLAN.md, run as pre-registered)

`python -m research.cjh.injury_check`. Snapshot 2026-10-29T1835Z, the latest before the first 2026-27 tip (Nov 1,
14:34 UTC); sha256 matched snapshots.csv. The Nov 2 snapshot came after the first tip and is not used. Player values
come from the private snapshot and are not copied here.

| Player | Team | Valued from | Material | In a box score Nov 3-9 | On ESPN's report at T-60 |
|---|---|---|---|---|---|
| Donnie Freeman | St. John's | 2025-26 line (Syracuse) | yes | no | no |
| Brandon McCoy | Michigan | projection | yes | no | no |
| Asa Thomas | Illinois Chicago | 2025-26 line (Furman) | yes | no | no |
| Sean Register Jr. | Liberty | unvalued | no | no | no |
| Tye Dorset | Merrimack | projection | yes | no | no |
| L.J. Cason | Miami FL | 2025-26 line (Michigan) | yes | no | no |
| Ty Rodgers | Boise St. | unvalued | no | no | no |
| Nick Anderson | San Diego St. | 2025-26 line (Rice) | yes | no | no |
| Jordan McCullum | East Tennessee St. | projection | yes | no | no |
| Zac Foster | Clemson | projection | yes | no | no |

- **List accuracy:** none of the 10 appeared in a 2026-27 box score Nov 3-9. The list was right.
- **ESPN:** no player was on ESPN's report, because ESPN's injuries feed returned an empty list on every pull this season
  (injuries/log.csv was never written; research/injury_reports/PLUMBING.md).
- **Market vs our model, first two games of the 8 teams with a material player out (11 team-games with a close and a
  verified tip):** market margin minus our projection -0.41 points on average (all other 449 opening-week team-games
  +0.01). Result minus close -10.73 (others +0.26): descriptive, 11 games.
- **Our logged plays on those games:** 12 (9 main, 3 band B), 5-7 overall.
- **Decision rule:** material players mostly absent from ESPN's report: yes. Close at least 1 point further against
  those teams than our projection: no (-0.41). **Result: not needed.** The market did not price these absences
  differently from our model in the opening week, so a preseason long-term-injury input is not built.

## Dec 15, 2026: Read 1, preseason-disagreement read (PLAN.md, run as pre-registered)

`python -m research.cjh.preseason_read`. Snapshot 2026-10-29T1835Z, the latest before the first 2026-27 tip (Nov 1,
14:34 UTC); sha256 of preseason_projections.json matched snapshots.csv. Our side: audit/out/frozen_preseason_prior_2027.csv.
CJH's ratings stay in the private data repo; only our counts and coefficients are below.

**Teams:** CJH 365, matched 364 through the KenPom crosswalk (unmatched: Southern Mississippi). Team disagreement SD,
points per 100: d 2.80, u 5.10, tau 0.90.

**Games and exclusions:** 1,700 D-I vs D-I completed games Nov 3-Dec 12 (ESPN's completed games; the card files'
scores are last-run snapshots and were not used). Excluded: no live projection 0; a team not matched to CJH 11; no
primary close (protocol rule, cbb/clv_primary.py) 542. Kept and re-oriented: 4 games where the card's home/away was
swapped against ESPN's. **1,147 games in the primary test** (1,135 with an opener spread, 1,123 with an opener total).
G_m SD 2.61 points, G_t SD 5.29.

**Primary (date-clustered SEs, 40 dates):** (home margin + closing home spread) on G_m: slope +0.018 (SE 0.156), 95%
[-0.288, +0.324]; intercept -0.170. **FAIL**: the interval includes 0. CJH's preseason disagreement with our prior
carries no information beyond the closing spread. The idea is closed for the 2027-28 prior blend.

**Secondary (never decisive):**
- Totals vs close on G_t: slope -0.196 (SE 0.093), 95% [-0.379, -0.014]. Negative: where CJH saw more scoring than
  our prior, games finished slightly under the close.
- At the opener: margin on G_m +0.090 (SE 0.163), [-0.230, +0.411]; totals on G_t -0.167 (SE 0.097), [-0.358, +0.024].
- Our model's residual: margin on G_m +0.248 (SE 0.163), [-0.072, +0.568]; totals on G_t -0.144 (SE 0.094),
  [-0.329, +0.041].
- Our main plays on test games, by whether CJH's disagreement points the play's way (flat units at recorded prices,
  primary CLV in points):

  | Market | CJH | Plays | Record | Win % | Flat units | Primary CLV |
  |---|---|---|---|---|---|---|
  | Spread | agrees | 200 | 124-75-1 | 62.3% | +36.41 | +1.67 |
  | Spread | disagrees | 330 | 167-162-1 | 50.8% | -12.18 | +1.42 |
  | Total | agrees | 321 | 164-154-3 | 51.6% | -4.49 | +1.58 |
  | Total | disagrees | 434 | 244-188-2 | 56.5% | +35.28 | +1.53 |

  The spread split is large in results but small in CLV (+1.67 vs +1.42), and totals point the other way; with the
  primary test failing, this is noted, not acted on.
