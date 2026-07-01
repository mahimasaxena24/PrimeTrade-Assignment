import logging

from bot.client import place_futures_order


logger = logging.getLogger(__name__)


def place_order(order_request):
    order_params = build_order_params(order_request)
    logger.info("Prepared order parameters: %s", order_params)
    return place_futures_order(order_params)


def build_order_params(order_request):
    order_type = order_request["order_type"]

    params = {
        "symbol": order_request["symbol"],
        "side": order_request["side"],
        "type": order_type,
        "quantity": order_request["quantity"],
        "newOrderRespType": "RESULT",
    }

    if order_type == "LIMIT":
        params["timeInForce"] = "GTC"
        params["price"] = order_request["price"]

    if order_type == "STOP_MARKET":
        params["stopPrice"] = order_request["stop_price"]

    return params
