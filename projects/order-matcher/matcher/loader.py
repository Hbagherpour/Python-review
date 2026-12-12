#In loader.py, write load_orders(path) like the earlier loaders: convert the numbers, skip bad rows with a logged warning, and return (orders, skipped)
#Keep the orders in file order
import csv
import logging
from pathlib import Path

logger = logging.getLogger(__name__)

VALID_SIDES = {"BUY", "SELL"}

def load_orders(path: Path) -> tuple[list[dict], list[dict]]:
    orders = []
    skipped = []
    try:
        with open(path, 'r', encoding='utf-8', newline='') as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    side = row["side"].strip().upper()
                    if side not in VALID_SIDES:
                        logger.warning("Skipping order with invalid side: %s", row)
                        skipped.append(row)
                        continue
                    order = {
                        "order_id": int(row["order_id"]),
                        "side": side,
                        "price": float(row["price"]),
                        "quantity": int(row["quantity"])
                    }
                    if order["price"] <= 0 or order["quantity"] <= 0:
                        logger.warning("Skipping non-positive order: %s", row)
                        skipped.append(row)
                        continue
                    orders.append(order)
                except (ValueError, KeyError, TypeError, AttributeError) as e:
                    logger.warning("Skipping bad row: %s, error: %s", row, e)
                    skipped.append(row)
            
    except FileNotFoundError:
        logger.error("Orders file not found: %s", path)

    return orders, skipped