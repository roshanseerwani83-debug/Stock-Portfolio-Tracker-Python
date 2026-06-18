stock_prices = {
    "APPLE": 180,
    "TESLA": 250,
    "GOOGLE": 150,
    "MICROSOFT": 300
}

total_investment = 0

while True:
    stock = input("Enter stock name (or 'done' to finish): ").upper()

    if stock == "DONE":
        break

    if stock in stock_prices:
        quantity = int(input(f"Enter quantity of {stock}: "))
        investment = stock_prices[stock] * quantity
        total_investment += investment

        print(f"Investment in {stock}: ${investment}")
    else:
        print("Stock not available.")

print("\nTotal Investment Value: $", total_investment)