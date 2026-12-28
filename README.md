# Scrapy PEP Parser

<!-- TECH_STACK:START layout="inline" -->
<p>
  <a href="https://github.com/briliov?tab=repositories&topic=python"><img src="https://raw.githubusercontent.com/briliov/gh-readme-hub/master/assets/badges/python.svg" alt="PYTHON" vspace="4" hspace="3"></a>
  <a href="https://github.com/briliov?tab=repositories&topic=pytest"><img src="https://raw.githubusercontent.com/briliov/gh-readme-hub/master/assets/badges/pytest.svg" alt="PYTEST" vspace="4" hspace="3"></a>
</p>
<!-- TECH_STACK:END -->

**Scrapy PEP Parser**: an asynchronous web scraper built on the Scrapy framework to collect Python Enhancement Proposals (PEP) documentation from `peps.python.org`, aggregate status statistics, and export structured CSV reports.

## Author of the project

* **Egor Briliov** | [Backend Developer](https://github.com/briliov)
* **Telegram** | [@briliov](https://t.me/briliov)

## Project links

* **Repository:** [briliov/scrapy_parser_pep](https://github.com/briliov/scrapy_parser_pep)
* **Target Source:** [peps.python.org](https://peps.python.org)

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
