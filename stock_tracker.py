stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 320
}

total = 0

while True:
    stock = input("Enter stock name (or 'done'): ").upper()

    if stock == "DONE":
        break

    if stock in stocks:
        quantity = int(input("Enter quantity: "))
        total += stocks[stock] * quantity
    else:
        print("Stock not found!")

print("\nTotal Investment Value: $", total)

with open("portfolio.txt", "w") as file:
    file.write(f"Total Investment Value: ${total}")

print("Result saved in portfolio.txt")