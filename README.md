# NBA Duos

**Which pairs of teammates make each other better, and which make each other worse?**

This project looks at two-player combinations in the NBA. The goals:

- find the duos that work best together;
- find underrated duos that deserve more attention;
- find duos that seem to hurt each other;
- suggest players on other teams who might be a better fit.

## Status

Work in progress. It covers:

- **2026-27, season so far:** every team, using games up to 15 December 2026. This is about a third of a season, so results are early signs, not final answers.
- **2025-26, full season:** every team's top 6, plus each playoff team separately.

## The method in brief

- **Two-way lift.** For a pair A and B, split A's minutes into time with B and time without B. A's lift is his net rating (points scored minus points allowed, per 100 possessions) with B, minus his net rating without B. Every pair has two lifts, one for each player. Lifts are rebuilt from NBA.com's five-man lineup data.
- **Could it be luck?** Each team's games are redrawn 2,000 times (a game bootstrap) to give every lift a 90% range. A lift is called **clearly better** or **clearly worse** only when its whole range sits on one side of zero. Everything else is unclear.
- **Small samples are shown, not hidden.** Pairs with few minutes together are faded, and pairs that rarely play apart are outlined.

## Findings so far

**Who lifts whom, on every team (2026-27).** A checked grid of lifts for each team's main players. Most lifts are still unclear a third of the way into the season. Denver's core lifts each other the most; some single players clearly drag down several teammates.

![League summary](outputs/figures/league_matrices/league_summary.png)

**Underrated duos (2026-27).** An underrated duo is two rotation players (top 9 by minutes) who rarely play together, even though both are better off when they do. A first rule looking at every pair, bench included, mostly caught noise, so it was narrowed to rotation players. Twelve pairs have both lifts clearly better. Across the league, rotation pairs that play a lot together lift each other more often than pairs that don't: coaches mostly get it right.

![Underrated rotation pairs](outputs/figures/underrated_rotation_pairs.png)

**The most mutual pairs of 2025-26.** The 15 pairs from each team's top 6 with the largest combined lift, where both players were better off. Charlotte's core (Miller, Ball, Diabaté) forms a web of mutual pairs.

![Most mutual pairs, 2025-26](outputs/figures/2025_26/most_mutual_pairs.png)

The grids for every team are in `outputs/figures/league_matrices/` (2026-27) and `outputs/figures/2025_26/` (2025-26, with playoff teams in `playoffs/`). Each chart also has an interactive version with hover details in `outputs/html/`.

## Notebooks

| Notebook | What it does |
|---|---|
| `0_data` | Downloads the Miami Heat's 2026-27 data (the pilot team) |
| `1_player_duos` | Each Heat player's partners, by net rating together |
| `2_two_way_lift` | The two-way lift, and fit maps for the Heat's starters |
| `3_uncertainty` | The game bootstrap: a 90% range for every lift |
| `4_league_data` | Downloads all 30 teams for 2026-27, up to 15 December 2026 |
| `5_league_matrices` | Every team's checked lift grid, and the league summary |
| `6_underrated` | A first rule for underrated duos, tested on every pair |
| `7_play_by_play_data` | Rotations and play-by-play for every game, used to measure garbage time |
| `8_underrated_rotation` | Underrated duos among rotation players, and the chart |
| `9_last_season_data` | Downloads 2025-26: regular season and playoffs |
| `10_last_season_matrices` | 2025-26 grids, the most mutual pairs, and the playoff grids |

The notebooks are written to be read by anyone who likes basketball, with no statistics background needed.

## Data

NBA.com statistics via [`nba_api`](https://github.com/swar/nba_api). Every response is cached on first download, so each request is made only once. Player headshots are from NBA.com.

For a few special-event games, NBA.com's rotation data doesn't add up. These games are rebuilt from NBA.com's live play-by-play and checked against the lineup data (notebook 7).

## Reproduce

```bash
python3.12 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m ipykernel install --user --name duos --display-name "Python (duos)"
jupyter lab
```

Run the notebooks in number order. The data notebooks (0, 4, 7 and 9) make many requests to NBA.com and take a while the first time.

## Structure

```
notebooks/   numbered notebooks, saved with outputs
outputs/     figures (PNG), interactive charts (HTML) and tables
data/        raw API cache and processed tables (not in git)
scripts/     small helpers (for example, cleaning saved notebooks)
```
