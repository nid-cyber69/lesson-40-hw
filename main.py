import tkinter as tk
from tkinter import messagebox

# Function to calculate interests
def calculate_interest():
    try:
        # Get user inputs
        principal = float(entry_principal.get())
        rate = float(entry_rate.get())
        time = float(entry_time.get())

        # Calculate Simple Interest
        simple_interest = (principal * rate * time) / 100

        # Calculate Compound Interest
        compound_interest = principal * ((1 + rate / 100) ** time - 1)

        # Display results
        label_result.config(
            text=f"Simple Interest: ₹{simple_interest:.2f}\nCompound Interest: ₹{compound_interest:.2f}",
            fg="green"
        )

    except ValueError:
        messagebox.showerror("Input Error", "Please enter valid numeric values!")

# Function to reset the fields
def reset_fields():
    entry_principal.delete(0, tk.END)
    entry_rate.delete(0, tk.END)
    entry_time.delete(0, tk.END)
    label_result.config(text="")

# --- GUI Setup ---
root = tk.Tk()
root.title("Simple & Compound Interest Calculator")
root.geometry("400x400")
root.config(bg="#746868")
root.resizable(False, False)

# Title Label
title_label = tk.Label(root, text="Interest Calculator", font=("Arial", 18, "bold"), bg="#9f9292")
title_label.pack(pady=15)

# Principal
label_principal = tk.Label(root, text="Principal Amount (₹):", font=("Arial", 12), bg="#9d9292")
label_principal.pack()
entry_principal = tk.Entry(root, width=25, font=("Arial", 12), justify="center")
entry_principal.pack(pady=5)

# Rate of Interest
label_rate = tk.Label(root, text="Rate of Interest (%):", font=("Arial", 12), bg="#958d8d")
label_rate.pack()
entry_rate = tk.Entry(root, width=25, font=("Arial", 12), justify="center")
entry_rate.pack(pady=5)

# Time Period
label_time = tk.Label(root, text="Time Period (years):", font=("Arial", 12), bg="#aba3a3")
label_time.pack()
entry_time = tk.Entry(root, width=25, font=("Arial", 12), justify="center")
entry_time.pack(pady=5)

# Calculate Button
btn_calculate = tk.Button(root, text="Calculate", font=("Arial", 12), bg="#d1ffd1", command=calculate_interest)
btn_calculate.pack(pady=10)

# Result Label
label_result = tk.Label(root, text="", font=("Arial", 14, "bold"), bg="#999494")
label_result.pack(pady=15)

# Reset Button
btn_reset = tk.Button(root, text="Reset", font=("Arial", 12), bg="#ffd1d1", command=reset_fields)
btn_reset.pack(pady=5)

# Run the Application
root.mainloop()