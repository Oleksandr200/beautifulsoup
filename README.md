# beautifulsoup

A small project for scraping Python vacancies from [jobs.dou.ua](https://jobs.dou.ua) using [BeautifulSoup](https://www.crummy.com/software/BeautifulSoup/).

## Scripts

- `scrapy_vacancies.py` — scrapes `https://jobs.dou.ua/vacancies/?category=Python` using `httpx` + `bs4`, saves results to `vacancies.csv` and `vacancies.json`.

The script parse vacancy title, company, salary from the HTML and print a summary.

## Requirements

Python 3.14+. Install dependencies:

```bash
uv sync
```

`pyproject.toml` declares `beautifulsoup4` as a dependency. `pandas`, and `httpx` are used by the scripts but are not yet declared — add them to `dependencies` in `pyproject.toml` and re-run `uv sync` before running the scripts.

## Usage

```bash
# Using the project's virtualenv
.venv/bin/python scrapy_vacancies.py
```

## Project layout

```
pyproject.toml    # project metadata and dependencies
scrape_dou.py     # requests-based scraper
scrapy_vacancies.py  # httpx-based scraper
```

## License

MIT