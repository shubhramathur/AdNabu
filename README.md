# AdNabu UI Automation Framework

This project is a UI test automation framework for a Shopify storefront using **Python**, **Pytest**, and **Selenium WebDriver**, organized with the **Page Object Model (POM)** pattern.

## Framework Summary

- Language: `Python 3.12+`
- Test runner: `pytest`
- UI automation: `selenium`
- Driver management: `webdriver-manager`
- Reporting: `pytest-html`
- Design pattern: `Page Object Model`
- Browser support: `Chrome` (default), `Firefox`

## Project Structure

```text
AdNabu/
├── pages/
│   ├── base_page.py
│   ├── password_page.py
│   ├── home_page.py
│   ├── search_results_page.py
│   └── product_page.py
├── tests/
│   ├── conftest.py
│   └── test_search_add_to_cart.py
├── reports/
├── pytest.ini
├── run_tests.py
└── requirements.txt
```

## Test Coverage (Current Suite)

`tests/test_search_add_to_cart.py` includes:

1. Store password login
2. Search by keyword
3. Open first product from results
4. Add product to cart
5. Verify cart count update

## Setup

1. Create and activate virtual environment:

```bash
python3 -m venv venv
source venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. (Optional) override store config with environment variables:

```bash
export STORE_URL="https://adnabu-store-assignment1.myshopify.com/password"
export STORE_PASSWORD="AdNabuQA"
```

## Run Tests

Run with Pytest directly:

```bash
pytest
```

Run on a specific browser:

```bash
pytest --browser=chrome
pytest --browser=firefox
```

Use helper runner:

```bash
python3 run_tests.py
python3 run_tests.py --browser firefox
python3 run_tests.py --all-browsers
```

## Reports

- Default Pytest report (from `pytest.ini`):  
  `reports/report.html`
- Browser-wise reports (from `run_tests.py`):  
  `reports/report_chrome.html`, `reports/report_firefox.html`

## Configuration Notes

- `pytest.ini` defines discovery rules, verbosity, and HTML reporting options.
- `tests/conftest.py` adds `--browser` CLI option and creates browser drivers.
- Store URL/password are read from `STORE_URL` and `STORE_PASSWORD` environment variables (with defaults in `conftest.py`).

## Run On Another Machine

1. Install `Python 3.12+`.
2. Install Chrome and/or Firefox.
3. Clone this repository.
4. Create venv and install dependencies.
5. Run:

```bash
./venv/bin/python run_tests.py
```

## Publish To GitHub (Public Repo)

```bash
git init
git add .
git commit -m "Initial commit: AdNabu UI automation framework"
git branch -M main
git remote add origin https://github.com/<your-username>/<your-repo>.git
git push -u origin main
```

Then in GitHub repository settings, set visibility to **Public** (or create the repo as public at creation time).

## Dependencies

From `requirements.txt`:

- `selenium==4.18.1`
- `pytest==8.0.2`
- `pytest-html==4.1.1`
- `webdriver-manager==4.0.1`
