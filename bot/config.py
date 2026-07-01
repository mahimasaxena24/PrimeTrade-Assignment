import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
ENV_FILE = BASE_DIR / ".env"
LOG_DIR = BASE_DIR / "logs"

FUTURES_TESTNET_URL = "https://testnet.binancefuture.com/fapi"
REQUEST_TIMEOUT = 10


def load_api_credentials():
    try:
        from dotenv import load_dotenv
    except ImportError as exc:
        raise ValueError(
            "Missing dependency: python-dotenv. Run 'pip install -r requirements.txt'."
        ) from exc

    load_dotenv(ENV_FILE)

    api_key = os.getenv("API_KEY")
    api_secret = os.getenv("API_SECRET")

    if not api_key or not api_secret:
        raise ValueError(
            "Missing API credentials. Add API_KEY and API_SECRET to a .env file."
        )

    return api_key, api_secret
