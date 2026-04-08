# Apple Photos Analysis

Exploratory analysis of a personal Apple Photos library. Covers shot volume over time, locations, and people — scoped to 2014 onwards.

> **Privacy note:** The library is read locally via `osxphotos`. No data is exported or shared. Any CSV/JSON/pickle exports are gitignored.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Usage

```bash
source .venv/bin/activate
jupyter notebook notebooks/exploration.ipynb
```

Reads your active Photos library directly — no export needed.

## Notebook sections

| # | Section | What it covers |
|---|---|---|
| 1 | Load library | Build a flat DataFrame (one row per photo) from the Photos library |
| 2 | Shot volume | Monthly/annual counts, average shots per day by year |
| 3 | Locations | Top countries & cities, interactive GPS map |
| 4 | People | Tag frequency, person × year heatmap, monthly trends for top 5 |
| 5 | Summary | One-cell library overview |

## Requirements

- macOS with an Apple Photos library
- People analysis relies on face tags configured in the Photos app
