# NBA Stories

Careful numbers about the NBA, explained in plain words, with honest uncertainty.

This repository holds the research behind a series of basketball posts. Each study is a set of numbered notebooks, written so that anyone who likes basketball can follow them, with no statistics background needed.

## Studies

| Study | Question | Status |
|---|---|---|
| [Duos](studies/duos/) | Which pairs of teammates make each other better, and which make each other worse? | Paused: league-wide results for 2026-27 (to 15 December) and 2025-26 |
| [Wiggins](studies/wiggins/) | What happened to Andrew Wiggins this season? | In progress |

More studies will be added here.

## Setting up

```bash
python3.12 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m ipykernel install --user --name stories --display-name "Python (stories)"
jupyter lab
```

Then open a study's `notebooks/` folder and run the notebooks in number order. Data comes from NBA.com via [`nba_api`](https://github.com/swar/nba_api) and is downloaded (and cached) by each study's data notebooks.

## Structure

```
studies/     one folder per study: notebooks, outputs (figures, interactive charts, tables), data (not in git)
scripts/     small shared helpers
```
