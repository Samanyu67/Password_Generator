import tkinter as tk
from tkinter import messagebox
import string
import secrets  # Use secrets for cryptographically secure passwords

def generate_password():
    length = int(length_spinbox.get())
    
    # Character sets
    chars = string.ascii_letters
    if include_numbers.get():
        chars += string.digits
    if include_symbols.get():
        chars += string.punctuation
        
    # Generate password
    password = ''.join(secrets.choice(chars) for _ in range(length))
    
    # Display in entry box
    password_entry.delete(0, tk.END)
    password_entry.insert(0, password)

def copy_to_clipboard():
    password = password_entry.get()
    if password:
        root.clipboard_clear()
        root.clipboard_append(password)
        messagebox.showinfo("Success", "Password copied to clipboard!")

# --- UI Setup ---
root = tk.Tk()
root.title("Secure Password Generator")
root.geometry("350x300")

# Widgets
label = tk.Label(root, text="Password Length:")
label.pack(pady=5)

length_spinbox = tk.Spinbox(root, from_=8, to=32, width=5)
length_spinbox.pack()

include_numbers = tk.BooleanVar(value=True)
numbers_check = tk.Checkbutton(root, text="Include Numbers", variable=include_numbers)
numbers_check.pack()

include_symbols = tk.BooleanVar(value=True)
symbols_check = tk.Checkbutton(root, text="Include Symbols", variable=include_symbols)
symbols_check.pack()

generate_btn = tk.Button(root, text="Generate Password", command=generate_password)
generate_btn.pack(pady=10)

password_entry = tk.Entry(root, width=30)
password_entry.pack(pady=5)

copy_btn = tk.Button(root, text="Copy to Clipboard", command=copy_to_clipboard)
copy_btn.pack(pady=5)

root.mainloop()
