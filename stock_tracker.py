def main():
    print("\n--- Stock Portfolio Tracker ---\n")
    stock_prices = {
        "AAPL": 180,
        "TSLA": 250,
        "GOOG": 2700,
        "MSFT": 320,
        "AMZN": 3300,
        "NFLX": 400
    }
    total_investment = 0
    while True:
        stock_name = input("Enter stock name (or type 'done' to finish): ").upper()
        if stock_name == "DONE":
            break
        if stock_name not in stock_prices:
            print("Stock not found. Available stocks:", list(stock_prices.keys()))
            continue
        try:
            quantity = int(input("Enter quantity: "))
        except ValueError:
            print("Please enter a valid number.")
            continue
        price = stock_prices[stock_name]
        investment = price * quantity
        total_investment += investment
        print(f"Added {stock_name}: {quantity} shares = ${investment}\n")
    print("\nTotal Investment Value: $", total_investment)
if __name__ == "__main__":
    main()