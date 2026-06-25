# CI Dashboard Report

[![CI](https://github.com/Bandi-Rahul/ci-dashboard-report/actions/workflows/ci.yml/badge.svg)](https://github.com/Bandi-Rahul/ci-dashboard-report/actions/workflows/ci.yml)

A small tool that takes per-product CI build/test stats and rolls them up into
a single **sortable HTML report** — so you can skim the state of every product
in one place instead of opening a dozen dashboards.

> This is a generic, self-contained demo of an internal tool I built at work.
> The real version scraped live dashboards; this one reads sample JSON so it
> runs anywhere without any private data.

## What it does

- Reads per-product stats (open review queue, paused systems, latest build, last run)
- Flags any product whose last completed run has fallen **more than 10 builds behind** the newest build
- Writes a `report.html` with sortable columns and stale rows highlighted

## Run it

```bash
python generate_report.py sample_builds.json
# -> writes report.html
```

Open `report.html` in a browser and click any column header to sort.

## Stack

Python · HTML/JS (no external dependencies)
