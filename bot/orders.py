from binance.enums import *
from bot.client import client
from bot.logging_config import logger


def place_order(symbol, side, order_type, quantity, price=None):
    try:
        logger.info(
            f"Request: Symbol={symbol}, Side={side}, Type={order_type}, Quantity={quantity}, Price={price}"
        )

        if order_type == "MARKET":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=FUTURE_ORDER_TYPE_MARKET,
                quantity=quantity
            )

        elif order_type == "LIMIT":
            order = client.futures_create_order(
                symbol=symbol,
                side=side,
                type=FUTURE_ORDER_TYPE_LIMIT,
                quantity=quantity,
                price=price,
                timeInForce=TIME_IN_FORCE_GTC
            )

        else:
            raise ValueError("Invalid order type")

        logger.info(f"Response: {order}")

        print("\n========== ORDER SUCCESS ==========")
        print(f"Order ID      : {order.get('orderId')}")
        print(f"Status        : {order.get('status')}")
        print(f"Executed Qty  : {order.get('executedQty')}")
        print(f"Average Price : {order.get('avgPrice')}")
        print("===================================\n")

    except Exception as e:
        logger.error(str(e))
        print(f"\nOrder Failed: {e}")