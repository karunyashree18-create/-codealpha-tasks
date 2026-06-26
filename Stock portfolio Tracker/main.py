def track_portfolio():
    # Hardcoded dictionary for prices
    prices = {"AAPL": 180, "TSLA": 250, "GOOGL": 150, "AMZN": 175}
    portfolio = {}

    print("--- Stock Portfolio Tracker ---")
    while True:
        symbol = input("Enter stock symbol (or 'done' to finish): ").upper()
        if symbol == 'done':
            break
        if symbol in prices:
            qty = int(input(f"Enter quantity for {symbol}: "))
            portfolio[symbol] = portfolio.get(symbol, 0) + qty
        else:
            print("Stock symbol not found in our database.")

    # Calculate total
    total_value = 0
    print("\n--- Portfolio Summary ---")
    for symbol, qty in portfolio.items():
        value = qty * prices[symbol]
        total_value += value
        print(f"{symbol}: {qty} shares @ ${prices[symbol]} = ${value}")

    print(f"Total Investment Value: ${total_value}")

if __name__ == "__main__":
    track_portfolio()