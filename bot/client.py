import hashlib
import hmac
import time
import requests
from urllib.parse import urlencode

class BinanceFuturesClient:
    def __init__(self, api_key, api_secret, base_url, logger):
        self.api_key = api_key
        self.api_secret = api_secret
        self.base_url = base_url
        self.logger = logger

    def _generate_signature(self, params):
        query_string = urlencode(params)
        signature = hmac.new(
            self.api_secret.encode(),
            query_string.encode(),
            hashlib.sha256
        ).hexdigest()
        return signature

    def place_order(
        self,
        symbol,
        side,
        order_type,
        quantity,
        price=None
    ):
        endpoint = "/fapi/v1/order"

        params = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity,
            "timestamp": int(time.time() * 1000),
            "recvWindow": 5000
        }

        if order_type == "LIMIT":
            params["price"] = price
            params["timeInForce"] = "GTC"

        params["signature"] = self._generate_signature(params)

        headers = {
            "X-MBX-APIKEY": self.api_key
        }

        self.logger.info(f"REQUEST: {params}")

        try:
            response = requests.post(
                self.base_url + endpoint,
                headers=headers,
                params=params,
                timeout=15
            )

            response.raise_for_status()

            data = response.json()

            self.logger.info(f"RESPONSE: {data}")

            return data

        except requests.exceptions.HTTPError as e:
            self.logger.error(f"HTTP ERROR: {response.text}")
            raise Exception(f"Binance API Error: {response.text}") from e

        except requests.exceptions.RequestException as e:
            self.logger.error(f"NETWORK ERROR: {str(e)}")
            raise Exception(f"Network Error: {str(e)}") from e
