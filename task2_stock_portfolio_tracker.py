import csv

# Example stock prices (sample values, not live market prices)
STOCK_PRICES = {
    "AAPL": 180.00,
    "TSLA": 250.00,
    "GOOGL": 140.00,
    "MSFT": 420.00,
    "AMZN": 175.00
}


def get_positive_quantity():
    while True:
        value = input("Enter quantity: ").strip()
        try:
            quantity = int(value)
            if quantity <= 0:
                print("Quantity must be greater than zero.")
                continue
            return quantity
        except ValueError:
            print("Please enter a whole number.")


def main():
    portfolio = []
    total_investment = 0.0

    print("=== STOCK PORTFOLIO TRACKER ===")
    print("Available stocks and sample prices:")
    for symbol, price in STOCK_PRICES.items():
        print(f"{symbol}: ${price:.2f}")

    while True:
        symbol = input("\nEnter stock symbol (or DONE to finish): ").strip().upper()

        if symbol == "DONE":
            break

        if symbol not in STOCK_PRICES:
            print("Stock symbol not available. Please choose from the list.")
            continue

        quantity = get_positive_quantity()
        price = STOCK_PRICES[symbol]
        investment = price * quantity
        total_investment += investment

        portfolio.append({
            "Stock": symbol,
            "Quantity": quantity,
            "Price": f"{price:.2f}",
            "Investment": f"{investment:.2f}"
        })

        print(f"{quantity} shares of {symbol}: ${investment:.2f}")

    print("\n=== PORTFOLIO SUMMARY ===")
    if not portfolio:
        print("No stocks were added.")
        return

    for item in portfolio:
        print(
            f'{item["Stock"]} | Quantity: {item["Quantity"]} | '
            f'Price: ${item["Price"]} | Investment: ${item["Investment"]}'
        )

    print(f"\nTotal investment: ${total_investment:.2f}")

    save = input("Save portfolio to portfolio.csv? (y/n): ").strip().lower()
    if save == "y":
        with open("portfolio.csv", "w", newline="", encoding="utf-8") as csv_file:
            fieldnames = ["Stock", "Quantity", "Price", "Investment"]
            writer = csv.DictWriter(csv_file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(portfolio)
        print("Portfolio saved successfully to portfolio.csv.")


if __name__ == "__main__":
    main()
