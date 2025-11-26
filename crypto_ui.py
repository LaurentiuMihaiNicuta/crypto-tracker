from tkinter import *
from data_manager import DataManager
from tkinter import messagebox
from email_manager import EmailManager
COIN_NAMES = {
    "BTC": "Bitcoin",
    "ETH": "Ethereum",
    "DOGE": "Dogecoin",
    "ADA": "Cardano",
    "SOL": "Solana",
    "XRP": "XRP",
}

class CryptoUi:

    def __init__(self):
        self.window = Tk()
        self.window.title("Your Crypto Tracker")
        self.window.geometry("400x500")
        self.window.config(pady=30,padx=30)
        self.window.grid_columnconfigure(0, weight=1)

        self.instructions_label = Label(text="Please insert CRYPTO TICKERS like this BTC,ETH,DOGE,")
        self.instructions_label.config(pady=20)
        self.instructions_label.grid(row=0,column=0,columnspan=3,sticky="nsew")


        self.crypto_entries = Entry()
        self.crypto_entries.grid(row=1,column=0,sticky='w')

        self.search_button = Button(text="Search",width=15,command=self.get_data)
        self.search_button.grid(row=1,column=1,sticky="w")


        self.window.mainloop()

    def get_data(self):
        if self.check_entry():
            entry_data = self.crypto_entries.get()
            data = DataManager(entry_data)
            coins = data.get_coins()
            print(coins)
            self.render(coins)
        else:
            answer = messagebox.askyesno(
                title="WE DONT WORK WITH THIS COIN.",
                message="DO YOU WANT TO SEND AN EMAIL ABOUT THIS?"
            )

            if answer:
                action = EmailManager(self.crypto_entries.get())

    def render(self, data):
        start_row = 2

        for i, coin in enumerate(data):
            row = start_row + i * 2  # câte 2 rânduri per coin

            ticker = coin["symbol"]
            name = COIN_NAMES.get(ticker, ticker)
            price = float(coin["last"])
            high = float(coin["highest"])
            low = float(coin["lowest"])
            change = float(coin.get("change", 0))


            Label(text=name, font=("Arial", 14, "bold")).grid(row=row, column=0, sticky="w")
            Label(text=f"${price:,.2f}").grid(row=row, column=1, sticky="w")


            arrow = "↑" if change > 0 else "↓" if change < 0 else "→"
            color = "green" if change > 0 else "red" if change < 0 else "gray"

            Label(text=f"{arrow} {change:.2f}%", fg=color).grid(row=row, column=2, sticky="w")
            Label(text=f"High: {high:.1f}  Low: {low:.1f}", fg="#555") \
                .grid(row=row + 1, column=0, columnspan=3, sticky="w", pady=(0, 10))

    def check_entry(self):
        data_is_valid = True
        for _ in self.crypto_entries.get().split(","):
            if _ not in COIN_NAMES:
                data_is_valid = False

        return data_is_valid











# app = CryptoUi()