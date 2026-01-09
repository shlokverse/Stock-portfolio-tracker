import csv

# Current market prices (hardcoded)
CURRENT_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 320,
    "AMZN": 135
}

portfolio = []

def show_stocks():
    print("\n📊 Available Stocks:")
    for stock, price in CURRENT_PRICES.items():
        print(f"{stock} : ${price}")

def add_stock():
    show_stocks()
    stock = input("\nEnter stock name: ").upper()

    if stock not in CURRENT_PRICES:
        print("❌ Stock not available")
        return

    quantity = int(input("Enter quantity: "))
    buy_price = float(input("Enter buy price per share: "))

    current_price = CURRENT_PRICES[stock]
    investment = buy_price * quantity
    current_value = current_price * quantity
    profit_loss = current_value - investment

    portfolio.append([
        stock, quantity, buy_price, current_price,
        investment, current_value, profit_loss
    ])

    print("✅ Stock added successfully")

def view_portfolio():
    if not portfolio:
        print("\n📭 Portfolio is empty")
        return

    print("\n📈 Portfolio Summary:")
    print("Index | Stock | Qty | Buy | Current | Invested | Value | P/L")

    total_pl = 0
    for i, item in enumerate(portfolio):
        print(f"{i} | {item[0]} | {item[1]} | {item[2]} | {item[3]} | {item[4]} | {item[5]} | {item[6]}")
        total_pl += item[6]

    print("\n💰 Total Profit/Loss:", total_pl)

def update_stock():
    if not portfolio:
        print("\n❌ Portfolio is empty")
        return

    view_portfolio()
    index = int(input("\nEnter index number to update: "))

    if index < 0 or index >= len(portfolio):
        print("❌ Invalid index")
        return

    quantity = int(input("Enter new quantity: "))
    buy_price = float(input("Enter new buy price: "))

    stock = portfolio[index][0]
    current_price = CURRENT_PRICES[stock]

    investment = quantity * buy_price
    current_value = quantity * current_price
    profit_loss = current_value - investment

    portfolio[index] = [
        stock, quantity, buy_price,
        current_price, investment,
        current_value, profit_loss
    ]

    print("✅ Stock updated successfully")

def delete_stock():
    if not portfolio:
        print("\n❌ Portfolio is empty")
        return

    view_portfolio()
    index = int(input("\nEnter index number to delete: "))

    if index < 0 or index >= len(portfolio):
        print("❌ Invalid index")
        return

    removed = portfolio.pop(index)
    print(f"🗑️ Stock {removed[0]} deleted successfully")

def save_to_csv():
    if not portfolio:
        print("\n❌ Nothing to save")
        return

    with open("portfolio.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "Stock", "Quantity", "Buy Price",
            "Current Price", "Investment",
            "Current Value", "Profit/Loss"
        ])
        writer.writerows(portfolio)

    print("\n📁 Portfolio saved to portfolio.csv")

def menu():
    while True:
        print("\n===== STOCK PORTFOLIO MENU =====")
        print("1. Add Stock")
        print("2. View Portfolio")
        print("3. Update Stock")
        print("4. Delete Stock")
        print("5. Save Portfolio to CSV")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            add_stock()
        elif choice == "2":
            view_portfolio()
        elif choice == "3":
            update_stock()
        elif choice == "4":
            delete_stock()
        elif choice == "5":
            save_to_csv()
        elif choice == "6":
            print("\n👋 Exiting program")
            break
        else:
            print("❌ Invalid choice")

print("📈 Welcome to Stock Portfolio Tracker")
menu()