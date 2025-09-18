import tkinter as tk
from tkinter import messagebox, simpledialog
import datetime

class ExpenseTrackerGUI:
    def __init__(self, master):
        self.master = master
        master.title("Simple Expense Tracker")
        master.geometry("600x400") # Set a default window size

        self.expenses = [] # List to store expense dictionaries

        # --- Frames ---
        self.input_frame = tk.Frame(master, padx=10, pady=10)
        self.input_frame.pack(pady=5)

        self.button_frame = tk.Frame(master, padx=10, pady=5)
        self.button_frame.pack(pady=5)

        self.summary_frame = tk.Frame(master, padx=10, pady=10, relief=tk.GROOVE, borderwidth=2)
        self.summary_frame.pack(pady=10, fill=tk.BOTH, expand=True)

        # --- Input Widgets ---
        tk.Label(self.input_frame, text="Amount:").grid(row=0, column=0, sticky="w", pady=2)
        self.amount_entry = tk.Entry(self.input_frame)
        self.amount_entry.grid(row=0, column=1, sticky="ew", pady=2)

        tk.Label(self.input_frame, text="Category:").grid(row=1, column=0, sticky="w", pady=2)
        self.category_entry = tk.Entry(self.input_frame)
        self.category_entry.grid(row=1, column=1, sticky="ew", pady=2)

        tk.Label(self.input_frame, text="Description:").grid(row=2, column=0, sticky="w", pady=2)
        self.description_entry = tk.Entry(self.input_frame)
        self.description_entry.grid(row=2, column=1, sticky="ew", pady=2)

        self.input_frame.grid_columnconfigure(1, weight=1) # Make the input fields expand

        # --- Buttons ---
        self.add_button = tk.Button(self.button_frame, text="Add Expense", command=self.add_expense)
        self.add_button.pack(side=tk.LEFT, padx=5)

        self.view_button = tk.Button(self.button_frame, text="View All Expenses", command=self.view_expenses)
        self.view_button.pack(side=tk.LEFT, padx=5)

        self.summarize_button = tk.Button(self.button_frame, text="Summarize Expenses", command=self.summarize_expenses)
        self.summarize_button.pack(side=tk.LEFT, padx=5)

        # --- Summary Display ---
        self.summary_text = tk.Text(self.summary_frame, wrap=tk.WORD, state=tk.DISABLED, height=10)
        self.summary_text.pack(fill=tk.BOTH, expand=True)
        self.summary_scrollbar = tk.Scrollbar(self.summary_frame, command=self.summary_text.yview)
        self.summary_scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.summary_text.config(yscrollcommand=self.summary_scrollbar.set)

    def _update_summary_display(self, content):
        """Helper to update the text widget."""
        self.summary_text.config(state=tk.NORMAL)
        self.summary_text.delete(1.0, tk.END)
        self.summary_text.insert(tk.END, content)
        self.summary_text.config(state=tk.DISABLED)

    def add_expense(self):
        """Adds a new expense from GUI inputs."""
        try:
            amount = float(self.amount_entry.get())
            if amount <= 0:
                messagebox.showerror("Invalid Input", "Amount must be a positive number.")
                return
        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter a valid number for amount.")
            return

        category = self.category_entry.get().strip()
        if not category:
            category = "Uncategorized"

        description = self.description_entry.get().strip()
        date = datetime.date.today().isoformat()

        expense = {"amount": amount, "category": category, "description": description, "date": date}
        self.expenses.append(expense)

        messagebox.showinfo("Success", "Expense added successfully!")
        # Clear input fields
        self.amount_entry.delete(0, tk.END)
        self.category_entry.delete(0, tk.END)
        self.description_entry.delete(0, tk.END)
        self.summarize_expenses() # Update summary automatically

    def view_expenses(self):
        """Displays all recorded expenses in the text area."""
        if not self.expenses:
            self._update_summary_display("No expenses recorded yet.")
            return

        display_text = "--- All Expenses ---\n"
        for i, expense in enumerate(self.expenses):
            display_text += (
                f"{i+1}. Date: {expense['date']}, "
                f"Category: {expense['category']}, "
                f"Amount: ${expense['amount']:.2f}, "
                f"Description: {expense['description']}\n"
            )
        display_text += "--------------------\n"
        self._update_summary_display(display_text)

    def summarize_expenses(self):
        """Provides summaries of expenses in the text area."""
        if not self.expenses:
            self._update_summary_display("No expenses to summarize.")
            return

        total_expenses = sum(expense['amount'] for expense in self.expenses)
        summary_output = f"--- Expense Summary ---\n"
        summary_output += f"Total Expenses: ₹{total_expenses:.2f}\n"

        # Summary by category
        expenses_by_category = {}
        for expense in self.expenses:
            category = expense['category'].lower() # Normalize category for consistent grouping
            expenses_by_category[category] = expenses_by_category.get(category, 0) + expense['amount']

        summary_output += "\nExpenses by Category:\n"
        for category, amount in sorted(expenses_by_category.items()):
            summary_output += f"  {category.capitalize()}: ₹{amount:.2f}\n"
        summary_output += "-----------------------\n"

        self._update_summary_display(summary_output)

# Main part of the application
if __name__ == "__main__":
    root = tk.Tk()
    app = ExpenseTrackerGUI(root)
    root.mainloop()