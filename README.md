# Binance Futures Testnet Trading Bot 🚀

A professional-grade Python CLI trading bot for placing **MARKET** and **LIMIT** orders on the **Binance Futures Testnet (USDT-M)**.

Built with clean architecture, validation, logging, reusable components, and robust error handling.

---

## 📌 Features

✅ Place **MARKET** orders  
✅ Place **LIMIT** orders  
✅ Supports both **BUY** and **SELL**  
✅ Binance Futures **USDT-M Testnet** integration  
✅ Command-line interface using `argparse`  
✅ Structured and reusable codebase  
✅ Input validation and exception handling  
✅ Detailed API request/response logging  
✅ Beginner-friendly setup  

---

## 🛠️ Tech Stack

- Python 3.x
- Requests
- Binance Futures REST API
- argparse
- python-dotenv
- Logging module

---

## 📂 Project Structure

```text
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py            # Binance API wrapper
│   ├── orders.py            # Order response formatting
│   ├── validators.py        # Input validation
│   └── logging_config.py    # Logging setup
│
├── logs/
│   ├── market_order.log
│   ├── limit_order.log
│   └── trading_bot.log
│
├── cli.py                   # CLI entry point
├── requirements.txt
├── .env.example
└── README.md
```

---

## ⚡ Setup Instructions

### 1️⃣ Clone Repository

```bash
git clone https://github.com/shyamsj72/binance-futures-testnet-trading-bot.git
cd binance-futures-testnet-trading-bot
```

---

### 2️⃣ Create Virtual Environment

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### Linux / Mac

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 🔑 Binance Testnet Setup

Create a Binance Futures Testnet account:

https://testnet.binancefuture.com/en/futures/BTCUSDT

Generate:
- API Key
- Secret Key

---

## ⚙️ Environment Variables

Create a `.env` file in the project root:

```env
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_api_secret
BASE_URL=https://testnet.binancefuture.com
```

---

## ▶️ Running the Bot

# 📈 MARKET BUY

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

---

# 📉 MARKET SELL

```bash
python cli.py --symbol BTCUSDT --side SELL --type MARKET --quantity 0.001
```

---

# 📈 LIMIT BUY

```bash
python cli.py --symbol BTCUSDT --side BUY --type LIMIT --quantity 0.001 --price 50000
```

---

# 📉 LIMIT SELL

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 90000
```

---

## 🧾 Example Output

```text
ORDER REQUEST SUMMARY
-------------------------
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

---

## 📜 Logging

All logs are stored inside:

```text
logs/
```

Includes:
- API request payloads
- API responses
- Validation errors
- Network/API exceptions

Main log file:

```text
logs/trading_bot.log
```

---

## ✅ Validation & Error Handling

The bot handles:

- Invalid order side
- Invalid order type
- Missing LIMIT price
- Invalid quantity
- API failures
- Network issues
- Missing API credentials

---

## 📌 Assumptions

- Designed for Binance Futures **Testnet only**
- Uses **USDT-M Futures**
- LIMIT orders use `GTC` time-in-force
- Quantity precision depends on Binance symbol filters

---

## ⚠️ Important Note

The assignment mentions:

```text
https://testnet.binancefuture.com
```

However, Binance documentation may also reference:

```text
https://demo-fapi.binance.com
```

Update `BASE_URL` in `.env` if required.

---

## 🚀 Future Improvements

- Stop-Limit orders
- Interactive CLI menus
- WebSocket live price streaming
- Position management
- Docker support
- Unit testing
- Lightweight dashboard UI

---

## 👨‍💻 Author

### Shyamjth K
- Python Developer
- AI & Full-Stack Enthusiast
- Salesforce Developer

GitHub:
https://github.com/shyamsj72

---

## 📄 License

This project is for educational and evaluation purposes only.
