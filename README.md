# Scrapy PEP Parser

![Python](https://img.shields.io/badge/python-black?style=for-the-badge&logo=python&logoColor=ffdd54)
![pytest](https://img.shields.io/badge/pytest-black.svg?style=for-the-badge&logo=pytest&logoColor=white)
![pytest](https://img.shields.io/badge/scrapy-black.svg?style=for-the-badge&logo=scrapy&logoColor=#60A839)
![Git](https://img.shields.io/badge/git-black.svg?style=for-the-badge&logo=git&logoColor=orange)

## About

**Scrapy PEP Parser**: an asynchronous web scraper built on the Scrapy framework to collect Python Enhancement Proposals (PEP) documentation from `peps.python.org`, aggregate status statistics, and export structured CSV reports.

## Author of the project

* **Egor Briliov** | [Backend Developer](https://github.com/briliov)
* **Telegram** | [@briliov](https://t.me/briliov)

## Project links

* **Repository:** [briliov/scrapy_parser_pep](https://github.com/briliov/scrapy_parser_pep)
* **Target Source:** [peps.python.org](https://peps.python.org)

## Tech Stack & Architecture

* **Core & Scraping:** Python 3.11, Scrapy (Asynchronous Engine, CSS Selectors, Custom Item Pipelines, Feed Exporters).
* **Data Processing:** Standard Library `csv`, `re`, `pathlib`, `collections.defaultdict`.
* **Testing & Code Quality:** Pytest, Flake8, and Ruff adhering strictly to PEP 8 and PEP 257 standards.

The scraper operates as a two-stage data pipeline:

1. **`PepSpider` (`pep_parse/spiders/pep.py`):** Traverses the numerical index table and extracts `number`, `name`, and `status` fields from individual PEP pages into `PepParseItem` containers.
2. **`PepParsePipeline` & `FEEDS` (`pep_parse/pipelines.py`, `pep_parse/settings.py`):** Streams raw PEP records into `results/pep_<timestamp>.csv` via built-in Feed Exporters while simultaneously aggregating status counts in memory to generate `results/status_summary_<timestamp>.csv` upon spider completion.

## How to Install & Run

### Local Development Setup

1. **Clone the repository:**

```bash
git clone https://github.com/briliov/scrapy_parser_pep.git
cd scrapy_parser_pep
```

1. **Create and activate a virtual environment:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

1. **Install project dependencies:**

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

1. **Launch the spider:**

```bash
scrapy crawl pep
```

*Note: Upon completion, two timestamped CSV reports will be generated inside the `results/` directory:*

* `pep_<YYYY-MM-DDTHH-MM-SS>.csv` — full list of PEPs (`number`, `name`, `status`).
* `status_summary_<YYYY-MM-DD_HH-MM-SS>.csv` — aggregated count per status with a `Total` summary row.

## Testing & Code Quality

* **Run automated test suite:**

```bash
pytest
```

* **Verify PEP 8 / PEP 257 compliance:**

```bash
flake8
```
