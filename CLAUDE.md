# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A Flask web dashboard that fetches real-time Brazilian stock data (PETR4, ITUB4, VALE3) from Yahoo Finance and renders three interactive Plotly charts: closing price, accumulated percentage variation since Jan 2025, and daily trading volume.

## Setup & Running

```powershell
cd projeto-acoes
pip install -r requirements.txt
python app.py
```

The app runs at `http://127.0.0.1:5000` in debug mode by default.

## Architecture

The entire backend is a single file (`projeto-acoes/app.py`):

- `ACOES` dict maps display names to B3 tickers (`.SA` suffix for Yahoo Finance)
- `CORES` dict maps the same names to brand hex colors used across all charts
- `buscar_dados()` downloads OHLCV data via `yf.download()` for all tickers, returning a dict of DataFrames
- Three chart functions (`grafico_preco`, `grafico_variacao`, `grafico_volume`) each accept the data dict and return Plotly HTML fragments via `fig.to_html(full_html=False)`
- The single route `/` calls all three in sequence and passes the HTML strings to `templates/index.html` via `render_template`

The template (`templates/index.html`) injects the chart HTML using `{{ var | safe }}` and uses Bootstrap 5 (CDN) for layout.

## Key Patterns

- `.squeeze()` is called on DataFrame columns before plotting to handle the multi-level column index `yf.download` returns when `auto_adjust=True`
- `grafico_variacao` normalizes prices to the first row (`close.iloc[0]`) to compute cumulative % change
- Adding a new stock requires updating both `ACOES` and `CORES` dicts — the chart functions iterate over them dynamically
