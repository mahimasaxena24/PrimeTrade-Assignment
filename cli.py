import argparse
import logging

from bot.client import BinanceClientError
from bot.logging_config import setup_logging
from bot.orders import place_order
from bot.validators import ValidationError, validate_order_input


logger = logging.getLogger(__name__)


def parse_args():
    parser = argparse.ArgumentParser(
        description="Place orders on the Binance USDT-M Futures Testnet."
    )
    parser.add_argument("--symbol", help="Trading pair symbol, for example BTCUSDT")
    parser.add_argument("--side", help="BUY or SELL")
    parser.add_argument(
        "--type",
        dest="order_type",
        help="Order type: MARKET, LIMIT, or STOP_MARKET",
    )
    parser.add_argument("--quantity", help="Order quantity")
    parser.add_argument("--price", help="Limit price. Required for LIMIT orders")
    parser.add_argument(
        "--stop-price",
        help="Trigger price. Required for STOP_MARKET orders",
    )
    return parser.parse_args()


def main():
    setup_logging()
    args = parse_args()

    try:
        order_request = validate_order_input(args)
        print_order_request(order_request)

        response = place_order(order_request)
        print_order_response(response)
        print("\nOrder placed successfully.")
        return 0
    except ValidationError as exc:
        logger.error("Validation error: %s", exc)
        print(f"\nInput error:\n{exc}")
        return 1
    except BinanceClientError as exc:
        logger.error("Order failed: %s", exc)
        print(f"\nOrder failed:\n{exc}")
        return 1


def print_order_request(order_request):
    print("\nOrder Request\n")
    print(f"Symbol: {order_request['symbol']}")
    print(f"Side: {order_request['side']}")
    print(f"Type: {order_request['order_type']}")
    print(f"Quantity: {order_request['quantity']}")

    if order_request["price"]:
        print(f"Price: {order_request['price']}")

    if order_request["stop_price"]:
        print(f"Stop Price: {order_request['stop_price']}")


def print_order_response(response):
    order_id = response.get("orderId") or response.get("algoId") or "-"
    status = response.get("status") or response.get("algoStatus") or "-"
    executed_quantity = response.get("executedQty") or response.get("cumQty") or "-"
    average_price = response.get("avgPrice") or "-"

    print("\nOrder Response\n")
    print(f"Order ID: {order_id}")
    print(f"Status: {status}")
    print(f"Executed Quantity: {executed_quantity}")
    print(f"Average Price: {average_price}")


if __name__ == "__main__":
    raise SystemExit(main())
