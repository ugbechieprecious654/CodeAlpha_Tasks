import json
import os

if os.path.exists("portfolio.json"):
    with open("portfolio.json", "r") as file:
        portfolio = json.load(file)
else:
    portfolio = [
        {"name": "Apple", "quantity": 5, "buy_price": 180, "current_price": 200},
        {"name": "Microsoft", "quantity": 3, "buy_price": 320, "current_price": 300},
        {"name": "Amazon", "quantity": 2, "buy_price": 150, "current_price": 150}
    ]

def save_portfolio():
    with open("portfolio.json", "w") as file:
        json.dump(portfolio, file)

while True:
    print("\n===== STOCK PORTFOLIO TRACKER =====")
    print("1. Add a stock")
    print("2. View portfolio")
    print("3. Calculate total value")
    print("4. Search for a stock")
    print("5. Exit")

    choice = input("Choose an option: ")
    if choice == "1":
        try:
            name = input("Enter stock name: ")
            quantity = int(input("Enter quantity: "))
            buy_price = float(input("Enter buy_price per share: "))
            current_price = float(input("Enter current price per share: "))

            new_stock = {
                "name": name,
                "quantity": quantity,
                "buy_price": buy_price,
                "current_price": current_price
            }

            portfolio.append(new_stock)
            save_portfolio()
            print("Stock added successfully!")

        except ValueError:
            print("Please enter a valid number. Stock not added.")
    elif choice == "2":
        for stock in portfolio:
            print("\nStock:", stock["name"])
            print("Quantity:", stock["quantity"])
            print("Buy Price:", stock["buy_price"])
            print("Current price:", stock["current_price"])
            stock_value = stock[ "quantity"] * stock["current_price"]
            profit_loss = (stock["current_price"] - stock["buy_price"]) * stock["quantity"]
            print("Investment value:", stock_value)
            print("Profit_Loss:", profit_loss)

    elif choice == "3":
        if not portfolio:
            print("Your portfolio is empty.")
            continue
            
        total_portfolio_value = 0
        total_profit_loss = 0
        best_stock = None
        worst_stock = None

        for stock in portfolio:
            stock_value = stock["quantity"] * stock["current_price"]
            profit_loss = (stock["current_price"] - stock["buy_price"]) * stock["quantity"]
            total_portfolio_value += stock_value
            total_profit_loss += profit_loss

            if best_stock is None or profit_loss > best_stock[1]:
                best_stock = (stock["name"], profit_loss)

            if worst_stock is None or profit_loss < worst_stock[1]:
                worst_stock = (stock["name"], profit_loss)

            print("\nStock:", stock["name"])
            print("Quantity:", stock["quantity"])
            print("Current Price:", stock["current_price"])
            print("Total value:", stock_value)
            print("Profit/Loss:", profit_loss)

        print("\nTotal Portfolio Value:", total_portfolio_value)
        print("Total Profit/Loss:", total_profit_loss)
        print("Best Performer:", best_stock[0], best_stock[1])
        print("Worst Performer:", worst_stock[0], worst_stock[1])

    elif choice == "4":
        search_name = input("Enter stock name to search: ")

        found = False

        for stock in portfolio:
            if stock["name"].lower() == search_name.lower():
                print("Stock found:", stock)
                found = True
                break

        if not found:
            print("Stock not found.")

    elif choice == "5":
        print("Thank you for using Stock Portfolio Tracker!")
        break

    else:
        print("Invalid choice. Try again.")
