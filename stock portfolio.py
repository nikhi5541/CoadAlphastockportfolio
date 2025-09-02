# TASK 2: Stock Portfolio Tracker

# Hardcoded stock prices dictionary
stock_prices = {
    "AAPL": 188,
    "TSLA": 250,
    "MSFT": 320,
    "GOOGL": 135,
    "AMZN": 140
}

# Function to calculate portfolio value
def portfolio_tracker():
    print("📈 Welcome to Stock Portfolio Tracker 📉")
    print("Available stocks and prices:")
    for stock, price in stock_prices.items():
        print(f"{stock}: ${price}")

    total_investment = 0
    portfolio = {}

    while True:
        stock_name = input("\nEnter stock symbol (or type 'done' to finish): ").upper()
        if stock_name == "DONE":
            break
        if stock_name not in stock_prices:
            print("❌ Stock not found! Please enter a valid symbol.")
            continue

        try:
            quantity = int(input(f"Enter quantity of {stock_name}: "))
        except ValueError:
            print("❌ Please enter a valid number.")
            continue

        cost = stock_prices[stock_name] * quantity
        portfolio[stock_name] = portfolio.get(stock_name, 0) + quantity
        total_investment += cost
        print(f"Added {quantity} shares of {stock_name} worth ${cost}")

    print("\n✅ Portfolio Summary:")
    for stock, qty in portfolio.items():
        print(f"{stock}: {qty} shares worth ${stock_prices[stock] * qty}")

    print(f"\n💰 Total Investment Value: ${total_investment}")

    # Optionally save result to file
    save = input("\nDo you want to save the result to a file? (yes/no): ").lower()
    if save == "yes":
        with open("portfolio.txt", "w") as f:
            f.write("Stock Portfolio Summary:\n")
            for stock, qty in portfolio.items():
                f.write(f"{stock}: {qty} shares worth ${stock_prices[stock] * qty}\n")
            f.write(f"\nTotal Investment Value: ${total_investment}\n")
        print("📂 Portfolio saved to portfolio.txt")

# Run the tracker
portfolio_tracker()