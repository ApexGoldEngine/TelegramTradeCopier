def classify_message(message: str) -> str:
    """
    Classifies a Telegram message into an action type.
    """

    if not message:
        return "IGNORE"

    text = message.upper()

    cancel_words = [
        "CANCEL",
        "CANCELLING",
        "DELETE ORDER",
        "REMOVE ORDER",
        "IGNORE TRADE",
        "ORDER CANCELLED",
    ]

    if any(word in text for word in cancel_words):
        if "BUY" in text:
            return "CANCEL_BUY_LIMITS"
        if "SELL" in text:
            return "CANCEL_SELL_LIMITS"
        return "CANCEL_ORDERS"

    breakeven_words = [
        "MOVE SL TO BE",
        "SL TO BE",
        "BREAKEVEN",
        "BREAK EVEN",
        "SECURE TRADE",
        "SECURE PROFITS",
    ]

    if any(word in text for word in breakeven_words):
        return "MOVE_SL_TO_BE"

    close_words = [
        "CLOSE ALL",
        "CLOSE TRADE",
        "CLOSE POSITION",
        "CLOSE NOW",
    ]

    if any(word in text for word in close_words):
        return "CLOSE_ALL"

    if "CLOSE HALF" in text or "CLOSE 50" in text:
        return "CLOSE_HALF"

    if "TP1" in text and ("HIT" in text or "DONE" in text):
        return "TP1_HIT"

    if "TP2" in text and ("HIT" in text or "DONE" in text):
        return "TP2_HIT"

    if "TP3" in text and ("HIT" in text or "DONE" in text):
        return "TP3_HIT"

    is_gold = "GOLD" in text or "XAUUSD" in text
    has_direction = "BUY" in text or "SELL" in text
    has_sl = "SL" in text or "STOP LOSS" in text
    has_tp = "TP" in text or "TAKE PROFIT" in text

    if is_gold and has_direction and has_sl and has_tp:
        return "NEW_TRADE_SIGNAL"

    return "IGNORE"