import tkinter as tk
from tkinter import messagebox, simpledialog
import random
import string
import matplotlib.pyplot as plt

# ====== KONFIGURACJA ======
NUM_ACTIONS = 10  # liczba akcji
UPDATE_INTERVAL = 5000  # 5 sekund w ms
START_BALANCE = 1000

# ====== DANE GRY ======
player = {
    "cash": START_BALANCE,
    "portfolio": {}
}

# Generowanie losowych akcji
actions = {}
for _ in range(NUM_ACTIONS):
    symbol = ''.join(random.choices(string.ascii_uppercase, k=3))
    price = round(random.uniform(10, 100), 2)
    actions[symbol] = {"price": price, "first_price": price, "history": [price]}

# ====== FUNKCJE ======
def update_prices():
    for symbol, data in actions.items():
        change = random.uniform(-2, 2)  # procentowa zmiana
        new_price = max(1, round(data["price"] * (1 + change/100), 2))
        data["price"] = new_price
        data["history"].append(new_price)
        # procentowa zmiana od pierwszej ceny
        pct_change = (new_price - data["first_price"]) / data["first_price"] * 100
        color = "green" if pct_change >= 0 else "red"
        action_buttons[symbol].config(
            text=f"{symbol}\n{new_price:.2f} zł\n{pct_change:+.2f}%",
            bg=color
        )
    # aktualizacja salda
    label_cash.config(text=f"Saldo: {player['cash']:.2f} zł")
    root.after(UPDATE_INTERVAL, update_prices)

def show_action_window(symbol):
    action = actions[symbol]
    win = tk.Toplevel(root)
    win.title(f"Dane akcji {symbol}")
    win.geometry("400x300")

    # ostatnie 24 pomiary = 2 min przy aktualizacji co 5 s
    recent_history = action["history"][-24:]
    first_price = recent_history[0] if recent_history else action["price"]
    last_price = recent_history[-1] if recent_history else action["price"]
    pct_change = (last_price - first_price) / first_price * 100

    tk.Label(win, text=f"{symbol}", font=("Arial", 16, "bold")).pack(pady=5)
    tk.Label(win, text=f"Aktualna cena: {last_price:.2f} zł").pack()
    tk.Label(win, text=f"Zmiana w ostatnich 2 min: {pct_change:+.2f}%").pack()

    def buy():
        amount = simple_input(f"Ile akcji {symbol} chcesz kupić?")
        if amount is None: return
        total = last_price * amount
        if total > player["cash"]:
            messagebox.showwarning("Błąd", "Nie masz tyle pieniędzy!")
        else:
            player["cash"] -= total
            player["portfolio"][symbol] = player["portfolio"].get(symbol, 0) + amount
            label_cash.config(text=f"Saldo: {player['cash']:.2f} zł")
            messagebox.showinfo("Kupiono", f"Kupiono {amount} akcji {symbol}")

    tk.Button(win, text="Kup akcje", width=20, command=buy).pack(pady=10)

    # wykres
    fig, ax = plt.subplots(figsize=(5,3))
    ax.plot(recent_history, marker='o', color='green' if pct_change >=0 else 'red')
    ax.set_title(f"{symbol} | {last_price:.2f} zł | {pct_change:+.2f}%")
    ax.set_xlabel("Pomiar co 5s")
    ax.set_ylabel("Cena")

    # wyświetlenie wykresu w Tkinter
    canvas = plt.backends.backend_tkagg.FigureCanvasTkAgg(fig, master=win)
    canvas.draw()
    canvas.get_tk_widget().pack()

def simple_input(prompt):
    return simpledialog.askinteger("Wejście", prompt, minvalue=1)

def sell_action(symbol):
    if symbol not in player["portfolio"] or player["portfolio"][symbol] == 0:
        messagebox.showwarning("Błąd", f"Nie masz akcji {symbol}!")
        return
    amount = simple_input(f"Ile akcji {symbol} chcesz sprzedać?")
    if amount is None: return
    if amount > player["portfolio"][symbol]:
        messagebox.showwarning("Błąd", "Nie masz tylu akcji!")
        return
    player["portfolio"][symbol] -= amount
    player["cash"] += amount * actions[symbol]["price"]
    label_cash.config(text=f"Saldo: {player['cash']:.2f} zł")
    messagebox.showinfo("Sprzedano", f"Sprzedano {amount} akcji {symbol}")

def show_portfolio():
    port_win = tk.Toplevel(root)
    port_win.title("Twój Portfel")
    row = 0
    for symbol, qty in player["portfolio"].items():
        if qty > 0:
            def sell_closure(s=symbol):
                sell_action(s)
            btn = tk.Button(port_win, text=f"{symbol}: {qty} szt.", width=20, command=sell_closure)
            btn.grid(row=row, column=0, padx=5, pady=5)
            row += 1

# ====== OKNO ======
root = tk.Tk()
root.title("Dynamiczna Symulacja Giełdy")
root.state('zoomed')  # pełny ekran

# Lewa kolumna: akcje
frame_actions = tk.Frame(root)
frame_actions.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)

action_buttons = {}
for symbol in actions:
    btn = tk.Button(
        frame_actions, 
        text=f"{symbol}\n{actions[symbol]['price']:.2f} zł\n0.00%", 
        width=24, height=4,  # 2x szersze
        command=lambda s=symbol: show_action_window(s)
    )
    btn.pack(pady=5)
    action_buttons[symbol] = btn

# Prawa kolumna: saldo i portfel
frame_right = tk.Frame(root)
frame_right.pack(side=tk.RIGHT, fill=tk.Y, padx=10, pady=10)

label_cash = tk.Label(frame_right, text=f"Saldo: {player['cash']:.2f} zł", font=("Arial", 16))
label_cash.pack(pady=10)

btn_portfolio = tk.Button(frame_right, text="Portfel Krypto", width=20, height=2, command=show_portfolio)
btn_portfolio.pack(pady=10)

# Start aktualizacji cen
root.after(UPDATE_INTERVAL, update_prices)

root.mainloop()