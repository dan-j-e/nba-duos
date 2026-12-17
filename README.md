# NBA Duos

**Which pairs of teammates make each other better, and which make each other worse?**

This project looks at two-player combinations in the NBA. The goals:

- find the duos that work best together;
- find underrated duos that deserve more attention;
- find duos that seem to hurt each other;
- suggest players on other teams who might be a better fit.

## Status

Early stage. The pilot covers every pair on the **Miami Heat in 2026-27 (season so far)**. A partial season is noisy, so results are early signs, not final answers.

## Data

NBA.com statistics via [`nba_api`](https://github.com/swar/nba_api). Every response is cached on first download, so each request is made only once.

## Reproduce

```bash
python3.12 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python -m ipykernel install --user --name duos --display-name "Python (duos)"
jupyter lab
```

Run the notebooks in number order, starting with `notebooks/0_data.ipynb`.

## Structure

```
notebooks/   numbered notebooks, saved with outputs
outputs/     figures (PNG), interactive charts (HTML) and tables
data/        raw API cache and processed tables (not in git)
```
