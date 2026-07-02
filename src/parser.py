import re
from config.settings import SYMBOL


def parse_signal(message: str) -> dict:
    """
    Extracts trade details from a Telegram signal message.
    """

    text = message.upper()

    direction = None
    if "BUY" in text:
        direction = "BUY"
    elif "SELL" in text:
        direction = "SELL"

    zone_match = re.search(
        r"(?:ZONE|ENTRY|BUY ZONE|SELL ZONE)\s*:?\s*(\d+\.?\d*)\s*[-–]\s*(\d+\.?\d*)",
        text,
    )

    sl_match = re.search(
        r"(?:SL|STOP LOSS)\s*:?\s*(\d+\.?\d*)",
        text,
    )

    tp_matches = re.findall(
        r"TP\d\s*:?\s*(\d+\.?\d*|HOLD|OPEN)",
        text,
    )

    return {
        "symbol": SYMBOL,
        "direction": direction,
        "entry_1": zone_match.group(1) if zone_match else None,
        "entry_2": zone_match.group(2) if zone_match else None,
        "sl": sl_match.group(1) if sl_match else None,
        "tps": tp_matches,
    }