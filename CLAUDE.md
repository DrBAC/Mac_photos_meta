# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project purpose

Exploratory analysis of a personal Apple Photos library: shot volume over time, locations, and people (face-tagged). Scoped to photos from 2014 onwards.

## Environment

```bash
source .venv/bin/activate
jupyter notebook notebooks/exploration.ipynb
```

Dependencies are in `requirements.txt`. The venv is `.venv/`.

## Key osxphotos API

- `PhotosDB()` — opens the default Photos library (no path needed on macOS)
- `db.photos()` — all photos; accepts keyword filters: `person=`, `from_date=`, `to_date=`
- `p.date` — `datetime` (may be `None`; always guard)
- `p.place` — `PlaceInfo5` object or `None`; location data is nested: `p.place.address.country`, `p.place.address.city`. Guard both `p.place` and `p.place.address` for `None`.
- `p.location` — `(latitude, longitude)` tuple or `None`
- `p.persons` — list of `Person` objects; `.name` on each
- `p.selfie`, `p.favorite`, `p.uuid` — bool/str metadata

## Notebook structure

`notebooks/exploration.ipynb` has five sections that build on a single base DataFrame (`df`) created in section 1:

1. **Load library** — iterates all photos, filters `< 2014`, builds `df` with one row per photo. Columns: `uuid`, `date`, `year`, `month`, `week`, `day`, `country`, `city`, `latitude`, `longitude`, `persons` (list), `is_selfie`, `favorite`.
2. **Shot volume** — monthly bar chart, annual totals, avg shots/day by year.
3. **Locations** — top countries/cities, interactive Plotly map (sampled to 5 000 points).
4. **People** — explodes the `persons` list column into `people_df`; person × year heatmap; monthly trend for top 5.
5. **Quick-look summary** — single-cell library overview.

## Data shape notes

- `persons` column in `df` is a Python `list`; use `df.explode('persons')` to get one row per person.
- Dates from `osxphotos` are timezone-aware; `pd.Timestamp(p.date)` normalises them for pandas operations.
- `p.place` and `p.location` are independent — a photo can have one without the other.
