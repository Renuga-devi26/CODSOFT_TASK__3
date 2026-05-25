
import tkinter as tk
from tkinter import messagebox
import random
import string

# Function to generate password
def generate_password():
    try:
        length = int(length_entry.get())

        if length <= 0:
            messagebox.showerror("Error", "Enter a valid password length")
            return

        characters = ""

        if var_upper.get():
            characters += string.ascii_uppercase

        if var_lower.get():
            characters += string.ascii_lowercase

        if var_digits.get():
            characters += string.digits

        if var_symbols.get():
            characters += string.punctuation

        if characters == "":
            messagebox.showerror("Error", "Select at least one option")
            return

        password = ''.join(random.choice(characters) for _ in range(length))

        password_output.delete(0, tk.END)
        password_output.insert(0, password)

    except ValueError:
        messagebox.showerror("Error", "Please enter numbers only")


# Create window
root = tk.Tk()
root.title("Password Generator")
root.geometry("400x400")
root.config(bg="lightblue")

# Title
title = tk.Label(root, text="PASSWORD GENERATOR", 
                 font=("Arial", 18, "bold"),
                 bg="lightblue")
title.pack(pady=10)

# Password length
length_label = tk.Label(root, text="Enter Password Length:",
                        font=("Arial", 12),
                        bg="lightblue")
length_label.pack()

length_entry = tk.Entry(root, font=("Arial", 12))
length_entry.pack(pady=5)

# Options
var_upper = tk.IntVar()
var_lower = tk.IntVar()
var_digits = tk.IntVar()
var_symbols = tk.IntVar()

tk.Checkbutton(root, text="Uppercase Letters (A-Z)",
               variable=var_upper,
               bg="lightblue").pack(anchor="w", padx=50)

tk.Checkbutton(root, text="Lowercase Letters (a-z)",
               variable=var_lower,
               bg="lightblue").pack(anchor="w", padx=50)

tk.Checkbutton(root, text="Numbers (0-9)",
               variable=var_digits,
               bg="lightblue").pack(anchor="w", padx=50)

tk.Checkbutton(root, text="Special Symbols (!@#$)",
               variable=var_symbols,
               bg="lightblue").pack(anchor="w", padx=50)

# Generate button
generate_btn = tk.Button(root,
                         text="Generate Password",
                         font=("Arial", 12, "bold"),
                         bg="green",
                         fg="white",
                         command=generate_password)
generate_btn.pack(pady=20)

# Output box
password_output = tk.Entry(root,
                           font=("Arial", 14),
                           width=30,
                           justify="center")
password_output.pack(pady=10)

# Run app
root.mainloop()