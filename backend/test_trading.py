from agents.trading_agent import trading


result = trading.analyze_market(
    "EURUSD",
    "H1"
)


print(result)
