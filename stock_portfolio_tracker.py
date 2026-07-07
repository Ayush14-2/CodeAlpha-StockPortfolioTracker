stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 175,
    "MSFT": 420,
    "AMZN": 190
}
portfolio = {}
total_value = 0
print("=== Stock Portfolio Tracker ===")
print("Available Stocks:", ", ".join(stock_prices.keys()))
while True:
    stock = input("\nEnter stock symbol (or type 'done' to finish): ").upper()
    if stock == "DONE":
        break
    if stock not in stock_prices:
        print("Stock not available in tracker.")
        continue
    quantity = int(input(f"Enter quantity of {stock}: "))
    portfolio[stock] = quantity
print("\n----- Portfolio Summary -----")
for stock, quantity in portfolio.items():
    investment = stock_prices[stock] * quantity
    total_value += investment
    print(f"{stock}: {quantity} shares x ${stock_prices[stock]} = ${investment}")
print(f"\nTotal Investment Value: ${total_value}")
with open("portfolio_summary.txt", "w") as file:
    file.write("Stock Portfolio Summary\n")
    file.write("-----------------------\n")
    for stock, quantity in portfolio.items():
        investment = stock_prices[stock] * quantity
        file.write(f"{stock}: {quantity} shares = ${investment}\n")
    file.write(f"\nTotal Investment Value: ${total_value}")
print("\nPortfolio saved to portfolio_summary.txt")