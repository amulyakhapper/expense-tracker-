
import tkinter as tk
from tkinter import messagebox

# Main window
root = tk.Tk()
root.title("My Expense Tracker")
root.geometry("600x600")
root.configure(bg="#172033")

income = 0
expenses = 0

# Functions
def add_income():
    global income

    try:
        amount = float(amount_entry.get())

        if amount <= 0:
            messagebox.showerror("Error", "Enter a positive amount")
            return

        income += amount
        update_balance()
        history.insert(tk.END, f"Income: +₹{amount:.2f}")
        amount_entry.delete(0, tk.END)

    except ValueError:
        messagebox.showerror("Error", "Enter a valid number")


def add_expense():
    global expenses

    try:
        amount = float(amount_entry.get())

        if amount <= 0:
            messagebox.showerror("Error", "Enter a positive amount")
            return

        expenses += amount
        update_balance()
        history.insert(tk.END, f"Expense: -₹{amount:.2f}")
        amount_entry.delete(0, tk.END)

    except ValueError:
        messagebox.showerror("Error", "Enter a valid number")


def update_balance():
    balance = income - expenses

    income_label.config(text=f"Total Income: ₹{income:.2f}")
    expense_label.config(text=f"Total Expenses: ₹{expenses:.2f}")
    balance_label.config(text=f"Balance: ₹{balance:.2f}")


# Heading
heading = tk.Label(
    root,
    text="MY EXPENSE TRACKER",
    font=("Arial", 22, "bold"),
    bg="#172033",
    fg="white"
)
heading.pack(pady=25)

# Amount input
amount_entry = tk.Entry(
    root,
    font=("Arial", 16),
    justify="center"
)
amount_entry.pack(pady=15)

amount_entry.insert(0, "")

# Buttons
income_button = tk.Button(
    root,
    text="Add Income",
    command=add_income,
    bg="#16a34a",
    fg="white",
    font=("Arial", 13, "bold"),
    width=18
)
income_button.pack(pady=8)

expense_button = tk.Button(
    root,
    text="Add Expense",
    command=add_expense,
    bg="#dc2626",
    fg="white",
    font=("Arial", 13, "bold"),
    width=18
)
expense_button.pack(pady=8)

# Information labels
income_label = tk.Label(
    root, text="Total Income: ₹0.00",
    font=("Arial", 15), bg="#172033", fg="white"
)
income_label.pack(pady=12)

expense_label = tk.Label(
    root, text="Total Expenses: ₹0.00",
    font=("Arial", 15), bg="#172033", fg="white"
)
expense_label.pack(pady=12)

balance_label = tk.Label(
    root, text="Balance: ₹0.00",
    font=("Arial", 18, "bold"), bg="#172033", fg="#38bdf8"
)
balance_label.pack(pady=12)

# Transaction history
tk.Label(
    root,
    text="Transaction History",
    font=("Arial", 16, "bold"),
    bg="#172033",
    fg="white"
).pack(pady=10)

history = tk.Listbox(
    root,
    width=45,
    height=8,
    font=("Arial", 12)
)
history.pack(pady=10)

# Run application
root.mainloop()
