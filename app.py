import customtkinter as ctk
import requests
import threading

URL = "http://api.nbp.pl/api/exchangerates/tables/A/?format=json"

class CurrencyApp(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Przelicznik Walut Online")
        self.geometry("420x360")

        ctk.set_appearance_mode("dark")

        self.rates = {}

        self.title_label = ctk.CTkLabel(self, text="Przelicznik PLN → Waluta", font=("Arial", 20))
        self.title_label.pack(pady=15)

        self.amount_entry = ctk.CTkEntry(self, placeholder_text="Podaj kwotę w PLN")
        self.amount_entry.pack(pady=10)

        self.currency_menu = ctk.CTkOptionMenu(self, values=["Ładowanie..."])
        self.currency_menu.pack(pady=10)

        self.convert_button = ctk.CTkButton(self, text="Przelicz", command=self.start_thread)
        self.convert_button.pack(pady=10)

        self.result_label = ctk.CTkLabel(self, text="")
        self.result_label.pack(pady=10)

        self.date_label = ctk.CTkLabel(self, text="")
        self.date_label.pack(pady=5)

        # wczytaj waluty przy starcie
        self.load_currencies()

    def load_currencies(self):

        try:
            response = requests.get(URL)
            data = response.json()

            rates_list = data[0]["rates"]
            self.date = data[0]["effectiveDate"]

            currencies = []

            for r in rates_list:
                code = r["code"]
                rate = r["mid"]

                currencies.append(code)
                self.rates[code] = rate

            currencies.sort()

            self.currency_menu.configure(values=currencies)
            self.currency_menu.set(currencies[0])

        except:
            self.result_label.configure(text="Błąd pobierania walut")

    def start_thread(self):
        t = threading.Thread(target=self.convert_currency)
        t.start()

    def convert_currency(self):

        try:
            amount = float(self.amount_entry.get())
            currency = self.currency_menu.get()

            rate = self.rates[currency]

            result = amount / rate

            self.result_label.configure(
                text=f"{amount:.2f} PLN = {result:.2f} {currency}"
            )

            self.date_label.configure(
                text=f"Kurs z dnia: {self.date}"
            )

        except Exception:
            self.result_label.configure(text="Błąd: wpisz poprawną kwotę")


if __name__ == "__main__":
    app = CurrencyApp()
    app.mainloop()