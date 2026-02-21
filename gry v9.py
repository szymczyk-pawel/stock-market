import tkinter as tk
from tkinter import messagebox, simpledialog
import random
import string
import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# ====== KONFIGURACJA ======
NUM_ACTIONS = 10
UPDATE_INTERVAL = 1000  # 1 sekunda
START_BALANCE = 1000

# ====== DANE GRY ======
player = {"cash": START_BALANCE, "portfolio": {}}

# Generowanie losowych akcji
actions = {}
for _ in range(NUM_ACTIONS):
    symbol = ''.join(random.choices(string.ascii_uppercase, k=3))
    price = round(random.uniform(10, 100), 2)
    actions[symbol] = {"price": price, "first_price": price, "history": [price]}

# ====== FUNKCJE ======
def update_prices():
    for symbol, data in actions.items():
        change = random.uniform(-1, 1)  # zmiana procentowa co sekundę
        new_price = max(1, round(data["price"] * (1 + change / 100), 2))
        data["price"] = new_price
        data["history"].append(new_price)
        pct_change = (new_price - data["first_price"]) / data["first_price"] * 100
        color = "green" if pct_change >= 0 else "red"
        qty = player["portfolio"].get(symbol, 0)
        action_buttons[symbol].config(
            text=f"{symbol}\n{new_price:.2f} zł\n{pct_change:+.2f}%\nIlość: {qty}",
            bg=color
        )
    update_portfolio_display()
    label_cash.config(text=f"Saldo: {player['cash']:.2f} zł")
    root.after(UPDATE_INTERVAL, update_prices)

def simple_input(prompt):
    return simpledialog.askinteger("Wejście", prompt, minvalue=1)

def show_action_window(symbol):
    action = actions[symbol]
    win = tk.Toplevel(root)
    win.title(f"Dane akcji {symbol}")
    win.geometry("600x400")

    current_price = action["price"]
    pct_change = (current_price - action["first_price"]) / action["first_price"] * 100

    tk.Label(win, text=f"{symbol}", font=("Arial", 16, "bold")).pack(pady=5)
    tk.Label(win, text=f"Aktualna cena: {current_price:.2f} zł").pack()
    tk.Label(win, text=f"Zmiana od startu: {pct_change:+.2f}%").pack()

    qty_label = tk.Label(win, text=f"Ilość w portfelu: {player['portfolio'].get(symbol,0)} szt.", font=("Arial",12))
    qty_label.pack(pady=5)

    def buy():
        amount = simple_input(f"Ile akcji {symbol} chcesz kupić?")
        if amount is None: return
        total = current_price * amount
        if total > player["cash"]:
            messagebox.showwarning("Błąd", "Nie masz tyle pieniędzy!")
        else:
            player["cash"] -= total
            player["portfolio"][symbol] = player["portfolio"].get(symbol,0) + amount
            qty_label.config(text=f"Ilość w portfelu: {player['portfolio'].get(symbol,0)} szt.")
            label_cash.config(text=f"Saldo: {player['cash']:.2f} zł")
            update_portfolio_display()
            messagebox.showinfo("Kupiono", f"Kupiono {amount} akcji {symbol}")

    def sell():
        if player["portfolio"].get(symbol,0) == 0:
            messagebox.showwarning("Błąd", "Nie masz tej akcji!")
            return
        amount = simple_input(f"Ile akcji {symbol} chcesz sprzedać?")
        if amount is None: return
        if amount > player["portfolio"][symbol]:
            messagebox.showwarning("Błąd", "Nie masz tylu akcji!")
            return
        player["portfolio"][symbol] -= amount
        player["cash"] += amount * current_price
        qty_label.config(text=f"Ilość w portfelu: {player['portfolio'].get(symbol,0)} szt.")
        label_cash.config(text=f"Saldo: {player['cash']:.2f} zł")
        update_portfolio_display()
        messagebox.showinfo("Sprzedano", f"Sprzedano {amount} akcji {symbol}")

    tk.Button(win, text="Kup akcje", width=20, command=buy).pack(pady=5)
    tk.Button(win, text="Sprzedaj akcje", width=20, command=sell).pack(pady=5)

    # Wykres kolorowych segmentów
    fig, ax = plt.subplots(figsize=(6,3))
    y = action["history"]
    x = list(range(len(y)))
    for i in range(1, len(y)):
        color = "green" if y[i] >= y[i-1] else "red"
        ax.plot([x[i-1], x[i]], [y[i-1], y[i]], color=color, linewidth=2)
    ax.set_title(f"{symbol} | {current_price:.2f} zł | {pct_change:+.2f}%")
    ax.set_xlabel("Pomiar co 1s")
    ax.set_ylabel("Cena")

    canvas = FigureCanvasTkAgg(fig, master=win)
    canvas.draw()
    canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

def update_portfolio_display():
    # usuń stare przyciski
    for widget in frame_portfolio.winfo_children():
        widget.destroy()
    # stwórz przyciski dla posiadanych akcji
    row = 0
    for symbol, qty in player["portfolio"].items():
        if qty > 0:
            btn = tk.Button(frame_portfolio, text=f"{symbol}: {qty} szt.", width=20,
                            command=lambda s=symbol: show_action_window(s))
            btn.pack(pady=3)
            row +=1

# ====== OKNO ======
root = tk.Tk()
root.title("Dynamiczna Giełda z Kupno/Sprzedaż i Portfelem")
root.state('zoomed')

# Lewa kolumna: akcje
frame_actions = tk.Frame(root)
frame_actions.pack(side=tk.LEFT, fill=tk.Y, padx=10, pady=10)

action_buttons = {}
for symbol in actions:
    qty = player["portfolio"].get(symbol,0)
    btn = tk.Button(
        frame_actions,
        text=f"{symbol}\n{actions[symbol]['price']:.2f} zł\n0.00%\nIlość: {qty}",
        width=24, height=4,
        command=lambda s=symbol: show_action_window(s)
    )
    btn.pack(pady=5)
    action_buttons[symbol] = btn

# Prawa kolumna: saldo i portfel
frame_right = tk.Frame(root)
frame_right.pack(side=tk.RIGHT, fill=tk.Y, padx=10, pady=10)

label_cash = tk.Label(frame_right, text=f"Saldo: {player['cash']:.2f} zł", font=("Arial", 16))
label_cash.pack(pady=10)

# Portfel
frame_portfolio = tk.Frame(frame_right)
frame_portfolio.pack(pady=10, fill=tk.X)

update_portfolio_display()

root.after(UPDATE_INTERVAL, update_prices)
root.mainloop()
