import argparse

from bot.orders import place_order
from bot.validators import (
    validate_side,
    validate_order_type,
    validate_quantity,
)


def main():
    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")

    parser.add_argument("--symbol", required=True, help="Trading Symbol (e.g. BTCUSDT)")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--quantity", required=True, type=float, help="Order Quantity")
    parser.add_argument("--price", type=float, help="Price (Required for LIMIT)")

    args = parser.parse_args()

    side = validate_side(args.side)
    order_type = validate_order_type(args.type)
    quantity = validate_quantity(args.quantity)

    if order_type == "LIMIT" and args.price is None:
        raise ValueError("LIMIT order requires --price")

    print("\n========== ORDER REQUEST ==========")
    print(f"Symbol   : {args.symbol}")
    print(f"Side     : {side}")
    print(f"Type     : {order_type}")
    print(f"Quantity : {quantity}")

    if args.price:
        print(f"Price    : {args.price}")

    print("===================================\n")

    place_order(
        symbol=args.symbol,
        side=side,
        order_type=order_type,
        quantity=quantity,
        price=args.price,
    )


if __name__ == "__main__":
    main()