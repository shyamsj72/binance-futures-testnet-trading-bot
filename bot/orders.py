def print_order_summary(symbol, side, order_type, quantity, price=None):
    print("\nORDER REQUEST SUMMARY")
    print("-" * 25)
    print(f"Symbol   : {symbol}")
    print(f"Side     : {side}")
    print(f"Type     : {order_type}")
    print(f"Quantity : {quantity}")

    if price:
        print(f"Price    : {price}")

def print_order_response(response):
    print("\nSUCCESS: Order placed successfully!")
    print("\nOrder Details:")
    print(f"Order ID      : {response.get('orderId')}")
    print(f"Status        : {response.get('status')}")
    print(f"Executed Qty  : {response.get('executedQty')}")

    avg_price = response.get("avgPrice") or response.get("price")

    if avg_price:
        print(f"Avg Price     : {avg_price}")
