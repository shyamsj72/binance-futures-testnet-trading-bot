import argparse
import os

from dotenv import load_dotenv

from bot.client import BinanceFuturesClient
from bot.logging_config import setup_logger
from bot.orders import (
    print_order_response,
    print_order_summary
)
from bot.validators import (
    validate_order_type,
    validate_price,
    validate_quantity,
    validate_side,
    validate_symbol
)

load_dotenv()

logger = setup_logger()

def main():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True)
    parser.add_argument("--price", required=False)

    args = parser.parse_args()

    try:
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price, order_type)

        print_order_summary(
            symbol,
            side,
            order_type,
            quantity,
            price
        )

        api_key = os.getenv("BINANCE_API_KEY")
        api_secret = os.getenv("BINANCE_API_SECRET")
        base_url = os.getenv(
            "BASE_URL",
            "https://testnet.binancefuture.com"
        )

        if not api_key or not api_secret:
            raise ValueError(
                "Missing API credentials in .env"
            )

        client = BinanceFuturesClient(
            api_key=api_key,
            api_secret=api_secret,
            base_url=base_url,
            logger=logger
        )

        response = client.place_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price
        )

        print_order_response(response)

    except Exception as e:
        logger.error(str(e))
        print(f"\nFAILED: {str(e)}")

if __name__ == "__main__":
    main()
