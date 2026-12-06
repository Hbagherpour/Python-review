# Price alert checker

A small command-line tool that reads price alerts from a JSON file, fetches current exchange rates from an API, and reports which alerts have triggered.

## Project Structure

```
price-alert-checker/
├── checker/
│   ├── __init__.py
│   ├── loader.py       ← reads alerts.json
│   ├── prices.py       ← gets rates from the API
│   └── rules.py        ← decides if an alert triggered
├── tests/
│   └── test_rules.py
├── alerts.json
├── main.py
├── README.md
└── .gitignore
```

## How It Works

# Price alert checker

A small command-line tool that reads price alerts from a JSON file, fetches current exchange rates from an API, and reports which alerts have triggered.

## Project Structure

```
price-alert-checker/
├── checker/
│   ├── __init__.py
│   ├── loader.py       ← reads alerts.json
│   ├── prices.py       ← gets rates from the API
│   └── rules.py        ← decides if an alert triggered
├── tests/
│   └── test_rules.py
├── alerts.json
├── main.py
├── README.md
└── .gitignore
```

## How It Works

- `loader.py` reads the JSON file and skips bad alerts with a logged warning. A missing file or broken JSON is logged and does not crash the program.
- `prices.py` fetches the current rate for a currency pair from the free Frankfurter API. If a request fails, it logs the error and returns nothing.
- `rules.py` contains `is_triggered(rate, condition, threshold)`.
- `main.py` takes `--file` (required) and `--triggered-only` (optional). It checks each alert, prints the result, skips any alert whose rate could not be fetched, and prints a final count.

**Rule:** an alert triggers only when the rate is *strictly* above or below the threshold. A rate exactly equal to the threshold does not trigger.

## Alerts File

```json
{
  "alerts": [
    { "base": "USD", "target": "EUR", "condition": "above", "threshold": 0.90 }
  ]
}
```
`condition` must be `"above"` or `"below"`, and `threshold` must be a number.

## How to Run It

```bash
python main.py --file alerts.json
python main.py --file alerts.json --triggered-only
```

Example output:

```
USD/EUR is 0.9258 (alert: above 0.9) -> TRIGGERED
USD/GBP is 0.7723 (alert: below 0.76) -> not triggered
EUR/JPY is 173.9500 (alert: above 160) -> TRIGGERED
Checked 3 alerts: 2 triggered, 0 failed
```
Bad alerts in the file are skipped, and a warning is logged for each one.

## How to Test It

```bash
python -m pytest
```
The tests check that `is_triggered` gives the right answer for "above", "below", the exact-threshold case, and an unknown condition. They do not call the API.
