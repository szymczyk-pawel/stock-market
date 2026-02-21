import tkinter as tk
from tkinter import messagebox
import yfinance as yf
import matplotlib.pyplot as plt

# ====== DANE GRY ======
tickery = ["AAPL", "MSFT", "GOOGL"]  # przykładowe spółki
prices = {t: 0 for t in tickery}

player = {"cash": 1000, "portfolio": {t: 0 for t in tickery}}

def pobierz_ceny():
    for t in tickery:
        dane = yf.Ticker(t)
        info = dane.history(period="1d")
        if not info.empty:
            prices[t] = round(info["Close"][-1], 2)
    aktualizuj_etykiety()

def aktualizuj_etykiety():
    label_cash.config(text=f"Pieniądze: {player['cash']}")
    for t in tickery:
        labels_prices[t].config(text=f"{t}: {prices[t]}")

def kup_akcje(ticker):
    ile = int(entry_amount.get())
    koszt = prices[ticker] * ile
    if koszt <= player["cash"]:
        player["cash"] -= koszt
        player["portfolio"][ticker] += ile
        aktualizuj_etykiety()
        messagebox.showinfo("Kupiono", f"Kupiono {ile} {ticker}")
    else:
        messagebox.showwarning("Błąd", "Za mało pieniędzy!")

def sprzedaj_akcje(ticker):
    ile = int(entry_amount.get())
    if player["portfolio"][ticker] >= ile:
        player["portfolio"][ticker] -= ile
        player["cash"] += prices[ticker] * ile
        aktualizuj_etykiety()
        messagebox.showinfo("Sprzedano", f"Sprzedano {ile} {ticker}")
    else:
        messagebox.showwarning("Błąd", "Nie masz tylu akcji!")

def pokaz_wykres():
    xs = list(range(len(prices_history[ticker_chosen.get()])))
    ys = prices_history[ticker_chosen.get()]
    plt.plot(xs, ys)
    plt.title(f"Wykres {ticker_chosen.get()}")
    plt.xlabel("Pomiar")
    plt.ylabel("Cena")
    plt.show()

# ====== ZAPIS HISTORII ======
prices_history = {t: [] for t in tickery}

def odswiez_historię():
    for t in tickery:
        prices_history[t].append(prices[t])

# ====== OKNO ======

root = tk.Tk()
root.title("Gra giełdowa GUI")

label_cash = tk.Label(root, text=f"Pieniądze: {player['cash']}")
label_cash.grid(row=0, column=0, columnspan=3)

labels_prices = {}
for i, t in enumerate(tickery):
    labels_prices[t] = tk.Label(root, text=f"{t}: {prices[t]}")
    labels_prices[t].grid(row=1, column=i)

btn_refresh = tk.Button(root, text="Pobierz ceny", command=lambda: [pobierz_ceny(), odswiez_historię()])
btn_refresh.grid(row=2, column=0, columnspan=3)

tk.Label(root, text="Ilość:").grid(row=3, column=0)
entry_amount = tk.Entry(root)
entry_amount.grid(row=3, column=1)

for i, t in enumerate(tickery):
    tk.Button(root, text=f"Kup {t}", command=lambda t=t: kup_akcje(t)).grid(row=4, column=i)
    tk.Button(root, text=f"Sprzedaj {t}", command=lambda t=t: sprzedaj_akcje(t)).grid(row=5, column=i)

ticker_chosen = tk.StringVar(root)
ticker_chosen.set(tickery[0])
tk.OptionMenu(root, ticker_chosen, *tickery).grid(row=6, column=0)
tk.Button(root, text="Pokaż wykres", command=pokaz_wykres).grid(row=6, column=1)

root.mainloop()