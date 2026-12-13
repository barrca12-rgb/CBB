# Injury sources: who reports first

Updated 2026-12-13 21:10 UTC by `cbb/injury_sources.py`. Logging since 2026-10-26; 43 game day(s) so far. Model's injury input: **rotowire**.

Material injuries: Out / Doubtful / Questionable, player with 10%+ of team minutes, first reported after logging began and before the team's next game. A line move is the spread moving 1+ point against the team at any book. Times are poll times (one run = 30 minutes).

| Source | Injuries | Coverage | First (or same run) | Median min behind first | Before the move | Median lead on move (min) | Players matched to ESPN ids |
|---|---:|---:|---:|---:|---:|---:|---:|
| espn | 0 |  |  |  |  |  |  |
| rotowire | 58 | 100% | 100% | 0 | 45% | 653 | 100% |
| covers | 0 | 0% |  |  | 0% |  | 0% |
| cbs | 0 | 0% |  |  | 0% |  |  |

58 material injuries; 33 matched to a line move.

Last pull per source:

| Source | OK | Rows | Teams matched | Unmatched teams | Error |
|---|---|---:|---:|---|---|
| espn | no | 0 |  |  | URLError: <urlopen error [Errno 104] Connection reset by peer> |
| rotowire | yes | 5 | 80% | Louisiana State |  |
| covers | yes | 130 | 95% | Miami (FL) Hurricanes; Mississippi Rebels; North Carolina State Wolfpack; Utah Runnin' Utes |  |
| cbs | yes | 0 |  |  |  |
