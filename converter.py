import tkinter as tk
from tkinter import ttk, messagebox
import requests

API = "https://open.er-api.com/v6/latest/"
CURRENCIES = ["USD", "EUR", "GBP", "INR", "JPY", "AUD", "CAD",
              "CHF", "CNY", "SGD", "AED", "HKD", "NZD", "ZAR"]


def convert():
    try:
        amount = float(amount_var.get())
    except ValueError:
        messagebox.showerror("Invalid input", "Please enter a valid number.")
        return

    src = from_var.get()
    dst = to_var.get()
    try:
        data = requests.get(API + src, timeout=10).json()
        if data.get("result") != "success":
            raise RuntimeError("API error")
        rate = data["rates"][dst]
        converted = round(amount * rate, 2)
        messagebox.showinfo(
            "Conversion Result",
            f"{amount} {src} = {converted} {dst}\n\n"
            f"1 {src} = {rate} {dst}\nUpdated: {data['time_last_update_utc']}"
        )
    except Exception as e:
        messagebox.showerror("Error", f"Could not fetch rates.\n{e}")


root = tk.Tk()
root.title("Currency Converter")
root.geometry("340x240")
root.resizable(False, False)

amount_var = tk.StringVar(value="1")
from_var = tk.StringVar(value="USD")
to_var = tk.StringVar(value="INR")

tk.Label(root, text="Amount").pack(pady=(16, 2))
tk.Entry(root, textvariable=amount_var).pack()

tk.Label(root, text="From").pack(pady=(10, 2))
ttk.Combobox(root, textvariable=from_var, values=CURRENCIES, state="readonly").pack()

tk.Label(root, text="To").pack(pady=(10, 2))
ttk.Combobox(root, textvariable=to_var, values=CURRENCIES, state="readonly").pack()

tk.Button(root, text="Convert", command=convert,
          bg="#667eea", fg="white").pack(pady=16)

root.mainloop()