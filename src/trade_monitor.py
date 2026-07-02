import time
from src.mt5_manager import (
    get_current_price,
    price_inside_zone,
    place_market_order,
)

# Stores all active signals waiting for execution
active_trades = []


def add_trade(trade: dict):
    """
    Adds a new trade to the monitoring list.
    """
    active_trades.append(trade)

    print("\nTrade added to monitor")
    print(trade)


def remove_trade(trade: dict):
    """
    Removes a completed or cancelled trade.
    """
    if trade in active_trades:
        active_trades.remove(trade)


def monitor_trades():
    """
    Continuously checks whether price has entered any trade zones.
    """

    if len(active_trades) == 0:
        return

    for trade in active_trades[:]:

        current_price = get_current_price(
            trade["symbol"],
            trade["direction"]
        )

        if current_price is None:
            continue

        if price_inside_zone(
            current_price,
            trade["entry_zone"][0],
            trade["entry_zone"][1]
        ):

            print("\nPRICE ENTERED ZONE")
            print("Provider:", trade["provider"])
            print("Current Price:", current_price)

            for layer in trade["layer_prices"]:
                place_market_order(trade, layer)

            remove_trade(trade)