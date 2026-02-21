import random
import matplotlib.pyplot as plt

# ====== USTAWIENIA ======
stocks = ["A", "B", "C"]
prices = {"A": 100, "B": 200, "C": 50}
price_history = {s: [prices[s]] for s in stocks}

players = {
    "Ty": {"cash": 1000, "portfolio": {"A": 0, "B": 0, "C": 0}},
    "Bot1": {"cash": 1000, "portfolio": {"A": 0, "B": 0, "C": 0}},
    "Bot2": {"cash": 1000, "portfolio": {"A": 0, "B": 0, "C": 0}},
    "Bot3": {"cash": 1000, "portfolio": {"A": 0, "B": 0, "C": 0}}
}

# ====== FUNKCJE ======

def show_status():
    print("\n=== TWÓJ STAN ===")
    print(f"💰 Pieniądze: {players['Ty']['cash']}")
    print("📦 Portfel:", players["Ty"]["portfolio"])
    print("📊 Ceny akcji:")
    for s in stocks:
        print(f"{s}: {prices[s]}")

def update_prices():
    for s in stocks:
        change = random.randint(-10, 10)
        prices[s] = max(1, prices[s] + change)
        price_history[s].append(prices[s])

def buy(player_name, stock, amount):
    player = players[player_name]

    if stock not in stocks:
        print("❌ Nie ma takiej akcji!")
        return

    if amount <= 0:
        print("❌ Musisz kupić przynajmniej 1!")
        return

    max_amount = player["cash"] // prices[stock]
    print(f"💡 Możesz kupić maksymalnie: {max_amount}")

    if amount > max_amount:
        print("❌ Nie masz tyle pieniędzy!")
        return

    cost = prices[stock] * amount
    player["cash"] -= cost
    player["portfolio"][stock] += amount
    print(f"✅ Kupiono {amount} akcji {stock} za {cost}")

def sell(player_name, stock, amount):
    player = players[player_name]

    if stock not in stocks:
        print("❌ Nie ma takiej akcji!")
        return

    if amount <= 0:
        print("❌ Musisz sprzedać przynajmniej 1!")
        return

    if player["portfolio"][stock] < amount:
        print("❌ Nie masz tyle akcji!")
        return

    player["cash"] += prices[stock] * amount
    player["portfolio"][stock] -= amount
    print(f"✅ Sprzedano {amount} akcji {stock} za {prices[stock]*amount}")

def bot_turn(bot_name):
    action = random.choice(["buy", "sell", "wait"])
    stock = random.choice(stocks)
    amount = random.randint(1, 3)

    if action == "buy":
        buy(bot_name, stock, amount)
    elif action == "sell":
        sell(bot_name, stock, amount)

def show_ranking():
    ranking = []
    for name, data in players.items():
        total = data["cash"]
        for s in stocks:
            total += data["portfolio"][s] * prices[s]
        ranking.append((name, total))

    ranking.sort(key=lambda x: x[1], reverse=True)

    print("\n🏆 RANKING:")
    for i, (name, value) in enumerate(ranking, 1):
        print(f"{i}. {name} - {value:.2f}")

def plot_prices():
    for s in stocks:
        plt.plot(price_history[s], label=s)
    plt.legend()
    plt.title("Wykres cen akcji")
    plt.xlabel("Tura")
    plt.ylabel("Cena")
    plt.show()

# ====== GRA ======

def game():
    turn = 1

    while True:
        print(f"\n--- TURA {turn} ---")
        show_status()

        print("\n1 - Kup")
        print("2 - Sprzedaj")
        print("3 - Następna tura")
        print("4 - Wykres")
        print("5 - Ranking")
        print("6 - Wyjście")

        choice = input("Twój wybór: ")

        if choice == "1":
            stock = input("Akcja (A/B/C): ").upper()
            if stock in stocks:
                max_amount = players["Ty"]["cash"] // prices[stock]
                print(f"💡 Możesz kupić maksymalnie: {max_amount}")
                amount = int(input("Ile: "))
                buy("Ty", stock, amount)
            else:
                print("❌ Zła akcja")

        elif choice == "2":
            stock = input("Akcja (A/B/C): ").upper()
            if stock in stocks:
                amount = int(input("Ile: "))
                sell("Ty", stock, amount)
            else:
                print("❌ Zła akcja")

        elif choice == "3":
            update_prices()
            # ruch botów
            for bot in ["Bot1", "Bot2", "Bot3"]:
                bot_turn(bot)
            turn += 1

        elif choice == "4":
            plot_prices()

        elif choice == "5":
            show_ranking()

        elif choice == "6":
            print("👋 Koniec gry")
            break

        else:
            print("❌ Zła opcja")