# Selenium WebDriver Test Automation Framework

A clean, beginner-friendly UI test automation framework built with
**Selenium WebDriver + Python + PyTest**, following the **Page Object Model**.

Built by **Kamola Nabieva** — Software QA Engineer (7+ years) specializing in
Selenium WebDriver, Python, PyTest, API testing, SQL, and Jenkins CI/CD.

## Tech stack
- Python 3.12
- Selenium WebDriver 4
- PyTest (fixtures, markers, parametrization)
- Allure + pytest-html reporting
- GitHub Actions CI

## Project structure
```
pages/            Page objects (BasePage, LoginPage, InventoryPage)
tests/            Test suites (login, inventory/cart)
utils/            Config + WebDriver factory
.github/workflows CI pipeline running smoke tests on every push
```

## How to run
```bash
pip install -r requirements.txt
pytest                 # run everything
pytest -m smoke        # run smoke tests only
pytest -m regression   # run regression tests only
```

Environment variables: `BROWSER` (chrome/firefox/edge), `HEADLESS` (true/false),
`BASE_URL`.

## Test coverage
- Login: valid login, locked-out user, wrong password, empty credentials (parametrized)
- Inventory: add single/multiple items to cart, cart badge, product list & prices

Tests run against the public SauceDemo practice site (https://www.saucedemo.com).
