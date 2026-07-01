# PrimeTrade Assignment

A small Python 3 command-line app for placing orders on the Binance USDT-M Futures Testnet.

It supports:

- MARKET orders
- LIMIT orders
- STOP_MARKET orders
- BUY and SELL sides

## Project Structure

```text
.
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│   └── config.py
├── logs/
├── cli.py
├── README.md
├── requirements.txt
├── .env.example
└── .gitignore
```

## Setup

Create and activate a virtual environment:

```bash
python -m venv .venv
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Copy the environment example:

```bash
copy .env.example .env
```

Add your Binance Futures Testnet credentials to `.env`:

```text
API_KEY=your_api_key
API_SECRET=your_api_secret
```

Use keys from the Binance Futures Testnet, not your live Binance account.

## Usage

Place a MARKET order:

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

Place a LIMIT order:

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 70000
```

Place a STOP_MARKET order:

```bash
python cli.py --symbol BTCUSDT --side SELL --type STOP_MARKET --quantity 0.001 --stop-price 65000
```

## Validation

The CLI validates input before sending an order:

- symbol is required
- side must be BUY or SELL
- type must be MARKET, LIMIT, or STOP_MARKET
- quantity must be greater than zero
- LIMIT orders require a positive price
- STOP_MARKET orders require a positive stop price

## Logging

Logs are written to:

```text
logs/trading_bot.log
```

The log file includes order requests, Binance responses, and errors.

## Assumptions

- LIMIT orders use `GTC` as the time in force.
- The app does not manage leverage, margin type, or position mode.
- Binance handles exchange-level checks such as symbol availability, lot size, and price tick size.
- API keys are loaded only from `.env`; they are never hardcoded.
