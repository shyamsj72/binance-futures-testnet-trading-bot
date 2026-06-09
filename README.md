# Binance Futures Testnet Trading Bot

A simplified Python trading bot for Binance Futures Testnet (USDT-M).

## Features

- Place MARKET and LIMIT orders
- Supports BUY and SELL
- CLI-based input using argparse
- Request/response logging
- Error handling and validation
- Structured project architecture

---

## Project Structure

```
trading_bot/
  bot/
    __init__.py
    client.py
    orders.py
    validators.py
    logging_config.py
  cli.py
  README.md
  requirements.txt
  .env.example
  logs/
```

---

## Setup

### 1. Clone Repository

```bash
git clone <your_repo_url>
cd trading_bot
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate:

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / Mac

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure API Keys

Copy:

```bash
.env.example -> .env
```

Add your Binance Futures Testnet credentials.

---

## Running Examples

### MARKET BUY

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### MARKET SELL

```bash
python cli.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.001
```

### LIMIT BUY

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000
```

### LIMIT SELL

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 80000
```

---

## Logging

Logs are stored in:

```
logs/trading_bot.log
```

Includes:

- API requests
- API responses
- Validation errors
- Network/API exceptions

---

## Assumptions

- Uses Binance Futures Testnet only
- Quantity precision depends on Binance symbol filters
- LIMIT orders use GTC time-in-force
- API keys must have Futures Testnet enabled

---

## Important Note

Assignment mentions:

```
https://testnet.binancefuture.com
```

Binance documentation may also reference:

```
https://demo-fapi.binance.com
```

Update BASE_URL in `.env` if needed.

---

## Sample Output

```
ORDER REQUEST SUMMARY
---------------------
Symbol   : BTCUSDT
Side     : BUY
Type     : MARKET
Quantity : 0.001

SUCCESS: Order placed successfully!

Order Details:
Order ID      : 12345678
Status        : FILLED
Executed Qty  : 0.001
Avg Price     : 65000
```
