from config.settings import LAYERS


def calculate_layers(entry_1, entry_2, layers):
    entry_1 = float(entry_1)
    entry_2 = float(entry_2)

    if layers == 1:
        return [entry_1]

    step = (entry_2 - entry_1) / (layers - 1)

    return [
        round(entry_1 + step * i, 2)
        for i in range(layers)
    ]


def create_trade_object(provider: str, signal: dict) -> dict:
    layer_prices = calculate_layers(
        signal["entry_1"],
        signal["entry_2"],
        LAYERS,
    )

    return {
        "provider": provider,
        "symbol": signal["symbol"],
        "direction": signal["direction"],
        "entry_zone": [signal["entry_1"], signal["entry_2"]],
        "layers": LAYERS,
        "layer_prices": layer_prices,
        "sl": signal["sl"],
        "tps": signal["tps"],
        "status": "READY_FOR_MT5",
    }