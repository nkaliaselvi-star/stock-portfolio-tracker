# Stock Portfolio Tracker
# CodeAlpha - Task 2

import json
import os

STOCK_PRICES = {
    "AAPL": 180.0,
    "TSLA": 250.0,
    "GOOGL": 140.0,
    "MSFT": 330.0,
    "INFY": 1500.0,
    "RELIANCE": 2450.0
}

FILE_NAME = "portfolio.json"
portfolio = {}

def load_portfolio():
    global portfolio
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            portfolio = json.load(file)
        print("Previous portfolio loaded successfully.")

def save_portfolio():
    with open(FILE_NAME, "w") as file:
        json.dump(portfolio, file)
    print("Portfolio saved successfully.")

def add_stock():
    symbol = input("Enter Stock Symbol (e.g. AAPL): ").upper()
    if symbol not in STOCK_PRICES:
        print("Stock not found in price list.")
        print(f"Available stocks: {list(STOCK_PRICES.keys())}")
        return
    try:
        quantity = int(input("Enter Quantity: "))
        buy_price = float(input("Enter Buy Price: "))
    except ValueError:
        print("Please enter valid numbers.")
        return
    if symbol in portfolio:
        portfolio[symbol]["quantity"] += quantity
    else:
        portfolio[symbol] = {"quantity": quantity, "buy_price": buy_price}
    print(f"{symbol} added successfully.")
    save_portfolio()

def remove_stock():
    symbol = input("Enter Stock Symbol to Remove: ").upper()
    if symbol in portfolio:
        del portfolio[symbol]
        print(f"{symbol} removed successfully.")
        save_portfolio()
    else:
        print("Stock not found in portfolio.")

def view_portfolio():
    if not portfolio:
        print("\nYour portfolio is empty.")
        return
    print("\n---------- MY PORTFOLIO ----------")
    total_investment = 0
    total_current_value = 0
    for symbol, data in portfolio.items():
        quantity = data["quantity"]
        buy_price = data["buy_price"]
        current_price = STOCK_PRICES.get(symbol, 0)
        investment = quantity * buy_price
        current_value = quantity * current_price
        profit_loss = current_value - investment
        total_investment += investment
        total_current_value += current_value
        print(f"{symbol} | Qty: {quantity} | Buy: ${buy_price} | Current: ${current_price} | P/L: ${profit_loss:.2f}")
    total_profit_loss = total_current_value - total_investment
    print("----------------------------------")
    print(f"Total Investment: ${total_investment:.2f}")
    print(f"Total Current Value: ${total_current_value:.2f}")
    print(f"Total Profit / Loss: ${total_profit_loss:.2f}")
    print("----------------------------------\n")

def main():
    load_portfolio()
    while True:
        print("1. Add Stock")
        print("2. Remove Stock")
        print("3. View Portfolio")
        print("4. Exit")
        choice = input("Enter your choice (1-4): ")
        if choice == "1":
            add_stock()
        elif choice == "2":
            remove_stock()
        elif choice == "3":
            view_portfolio()
        elif choice == "4":
            print("Thank you for using Stock Portfolio Tracker.")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
