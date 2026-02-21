import random

# startowe dane
cash = 1000
portfolio = {"A": 0, "B": 0, "C": 0}

prices = {
    "A": 100,
    "B": 200,
    "C": 50
}

def show_status():
    print("\n=== TWÓJ STAN ===")
    print(f"💰 Pieniądze: {cash}")
    print("📦 Portfel:", portfolio)
    print("📊 Ceny akcji:")
    for stock in prices:
        print(f"{stock}: {prices[stock]}")

def update_prices():
    for stock in prices:
        change = random.randint(-10, 10)
        prices[stock] = max(1, prices[stock] + change)

def buy():
    global cash
    stock = input("Którą akcję kupić (A/B/C)? ").upper()
    if stock in prices:
        amount = int(input("Ile sztuk? "))
        cost = prices[stock] * amount

        if cost <= cash:
            cash -= cost
            portfolio[stock] += amount
            print("✅ Kupiono!")
        else:
            print("❌ Za mało pieniędzy!")
    else:
        print("❌ Nie ma takiej akcji!")

def sell():
    global cash
    stock = input("Którą akcję sprzedać (A/B/C)? ").upper()
    if stock in prices:
        amount = int(input("Ile sztuk? "))
        if portfolio[stock] >= amount:
            cash += prices[stock] * amount
            portfolio[stock] -= amount
            print("✅ Sprzedano!")
        else:
            print("❌ Nie masz tyle akcji!")
    else:
        print("❌ Nie ma takiej akcji!")

def game():
    print("📈 Witaj w grze giełdowej!")
    turn = 1

    while True:
        print(f"\n--- TURA {turn} ---")
        show_status()

        print("\nCo chcesz zrobić?")
        print("1 - Kup akcje")
        print("2 - Sprzedaj akcje")
        print("3 - Następna tura")
        print("4 - Wyjdź")

        choice = input("Twój wybór: ")

        if choice == "1":
            buy()
        elif choice == "2":
            sell()
        elif choice == "3":
            update_prices()
            turn += 1
        elif choice == "4":
            print("👋 Koniec gry!")
            break
        else:
            print("❌ Zła opcja!")

# start gry
game()