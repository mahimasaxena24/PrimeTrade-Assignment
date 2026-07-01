import logging

from bot.config import FUTURES_TESTNET_URL, REQUEST_TIMEOUT, load_api_credentials


logger = logging.getLogger(__name__)


class BinanceClientError(Exception):
    pass


def create_futures_client():
    Client, _, _ = _load_binance_library()

    try:
        api_key, api_secret = load_api_credentials()
    except ValueError as exc:
        raise BinanceClientError(str(exc)) from exc

    client = Client(
        api_key,
        api_secret,
        requests_params={"timeout": REQUEST_TIMEOUT},
        ping=False,
    )
    client.FUTURES_URL = FUTURES_TESTNET_URL

    return client


def place_futures_order(order_params):
    _, BinanceAPIException, BinanceRequestException = _load_binance_library()
    ConnectionError, RequestException, Timeout = _load_request_exceptions()
    client = create_futures_client()

    try:
        logger.info("Order request: %s", order_params)
        response = client.futures_create_order(**order_params)
        logger.info("Order response: %s", response)
        return response
    except BinanceAPIException as exc:
        logger.exception("Binance API error")
        raise BinanceClientError(_format_binance_api_error(exc)) from exc
    except (BinanceRequestException, Timeout, ConnectionError) as exc:
        logger.exception("Network or request error")
        raise BinanceClientError(
            "Could not reach Binance Futures Testnet. Check your connection and try again."
        ) from exc
    except RequestException as exc:
        logger.exception("HTTP request error")
        raise BinanceClientError(
            "The request to Binance failed. Check the logs for more details."
        ) from exc


def _load_binance_library():
    try:
        from binance.client import Client
        from binance.exceptions import BinanceAPIException, BinanceRequestException
    except ImportError as exc:
        raise BinanceClientError(
            "Missing dependency: python-binance. Run 'pip install -r requirements.txt'."
        ) from exc

    return Client, BinanceAPIException, BinanceRequestException


def _load_request_exceptions():
    try:
        from requests.exceptions import ConnectionError, RequestException, Timeout
    except ImportError as exc:
        raise BinanceClientError(
            "Missing dependency: requests. Run 'pip install -r requirements.txt'."
        ) from exc

    return ConnectionError, RequestException, Timeout


def _format_binance_api_error(exc):
    code = getattr(exc, "code", None)
    message = getattr(exc, "message", None) or str(exc)

    if code == -2015 or "Invalid API-key" in message:
        return (
            "Binance rejected the API credentials. Check your Futures Testnet "
            "API key and secret."
        )

    if code:
        return f"Binance API error {code}: {message}"

    return f"Binance API error: {message}"
