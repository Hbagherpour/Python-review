import argparse
import logging
from pathlib import Path
from checker.loader import load_alerts
from checker.prices import get_rate
from checker.rules import is_triggered

logging.basicConfig(level=logging.INFO, format="%(asctime)s | %(levelname)s | %(name)s | %(message)s")

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--file", required=True, help="Path to the CSV file containing alert data")
    parser.add_argument("--triggered-only", action="store_true", help="Only display triggered alerts")
    args = parser.parse_args()

    # Load alerts from the specified file
    alerts = load_alerts(args.file)
    if not alerts:
        logging.info("No alerts found.")
        return

    triggered_count = 0
    failed_count = 0

    for alert in alerts:
        base = alert["base"]
        target = alert["target"]
        rate = get_rate(base, target)

        if rate is None:
            failed_count += 1
            print(f"{base}/{target}: could not get the rate, skipped")
            continue

        triggered = is_triggered(rate, alert["condition"], alert["threshold"])
        if triggered:
            triggered_count += 1

        if triggered or not args.triggered_only:
            status = "TRIGGERED" if triggered else "not triggered"
            print(f"{base}/{target} is {rate:.4f} (alert: {alert['condition']} {alert['threshold']}) -> {status}")

    print(f"Checked {len(alerts)} alerts: {triggered_count} triggered, {failed_count} failed")

if __name__ == "__main__":
    main()