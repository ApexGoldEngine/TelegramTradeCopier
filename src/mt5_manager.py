import MetaTrader5 as mt5
from config.settings import LOT_SIZE, DEVIATION, MAGIC_NUMBER


def connect_mt5() -> bool:
    if not mt5.initialize():
        print("MT5 connection failed")
        print("Error:", mt5.last_error())
        return False

    account_info = mt5.account_info()

    if account_info is None:
        print("MT5 connected, but no account is logged in.")
        return False

    print("MT5 connected successfully")
    print("Account:", account_info.login)
    print("Balance:", account_info.balance)
    print("Equity:", account_info.equity)

    return True


def get_current_price(symbol: str, direction: str):
    tick = mt5.symbol_info_tick(symbol)

    if tick is None:
        print("Could not get price for", symbol)
        return None

    if direction == "BUY":
        return tick.ask

    if direction == "SELL":
        return tick.bid

    return None


def price_inside_zone(price, entry_1, entry_2):
    high = max(float(entry_1), float(entry_2))
    low = min(float(entry_1), float(entry_2))

    return low <= price <= high


def place_market_order(trade: dict, layer_price: float):
    symbol = trade["symbol"]
    direction = trade["direction"]

    tick = mt5.symbol_info_tick(symbol)

    if tick is None:
        print("No tick data available.")
        return False

    if direction == "BUY":
        order_type = mt5.ORDER_TYPE_BUY
        price = tick.ask
    else:
        order_type = mt5.ORDER_TYPE_SELL
        price = tick.bid

    request = {
        "action": mt5.TRADE_ACTION_DEAL,
        "symbol": symbol,
        "volume": LOT_SIZE,
        "type": order_type,
        "price": price,
        "sl": float(trade["sl"]),
        "tp": float(trade["tps"][0]) if trade["tps"] else 0.0,
        "deviation": DEVIATION,
        "magic": MAGIC_NUMBER,
        "comment": f"{trade['provider']} layer {layer_price}",
        "type_time": mt5.ORDER_TIME_GTC,
        "type_filling": mt5.ORDER_FILLING_IOC,
    }

    result = mt5.order_send(request)

    print("Order send result:", result)

    return result.retcode == mt5.TRADE_RETCODE_DONE


def shutdown_mt5():
    mt5.shutdown()