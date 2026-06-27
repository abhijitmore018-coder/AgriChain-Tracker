import tkinter as tk
from tkinter import messagebox
from blockchain import Blockchain
import qrcode

bc = Blockchain()

# Functions
def add_block():
    role = role_var.get()
    data = entry.get()

    if data.strip() == "":
        messagebox.showwarning("Warning", "Please enter data!")
        return

    full_data = f"{role}: {data}"
    bc.add_block(full_data)

    entry.delete(0, tk.END)
    status_label.config(text="✔ Data added successfully", fg="green")

def show_chain():
    text.delete(1.0, tk.END)
    for block in bc.get_chain():
        text.insert(tk.END, f"🔷 BLOCK {block.index}\n", "header")
        text.insert(tk.END, f"📦 Data: {block.data}\n")
        text.insert(tk.END, "-"*50 + "\n\n")

def clear_data():
    text.delete(1.0, tk.END)
    status_label.config(text="Output cleared", fg="red")

def generate_qr():
    data = entry.get()
    if data.strip() == "":
        messagebox.showwarning("Warning", "Enter data for QR!")
        return

    img = qrcode.make(data)
    img.save("product_qr.png")

    messagebox.showinfo("QR Code", "QR Code saved as product_qr.png")

# Window
root = tk.Tk()
root.title("AgriChain Tracker")
root.geometry("750x600")
root.configure(bg="#ecf0f1")

# Title
tk.Label(root, text="🌾 AgriChain Tracker",
         font=("Segoe UI", 20, "bold"),
         bg="#ecf0f1").pack(pady=10)

# Dropdown
role_var = tk.StringVar(value="Farmer")

roles = ["Farmer", "Transport", "Retailer", "Customer"]

dropdown = tk.OptionMenu(root, role_var, *roles)
dropdown.config(width=15)
dropdown.pack(pady=5)

# Input
entry = tk.Entry(root, width=50, font=("Segoe UI", 12))
entry.pack(pady=10)

# Buttons Frame
btn_frame = tk.Frame(root, bg="#ecf0f1")
btn_frame.pack(pady=10)

tk.Button(btn_frame, text="Add Data",
          bg="#2ecc71", fg="white",
          width=12, command=add_block).grid(row=0, column=0, padx=5)

tk.Button(btn_frame, text="Show Blockchain",
          bg="#3498db", fg="white",
          width=15, command=show_chain).grid(row=0, column=1, padx=5)

tk.Button(btn_frame, text="Clear",
          bg="#e74c3c", fg="white",
          width=10, command=clear_data).grid(row=0, column=2, padx=5)

tk.Button(btn_frame, text="Generate QR",
          bg="#9b59b6", fg="white",
          width=12, command=generate_qr).grid(row=0, column=3, padx=5)

# Status
status_label = tk.Label(root, text="Ready", bg="#ecf0f1")
status_label.pack()

# Output
text = tk.Text(root, height=20, width=85)
text.pack(pady=10)

text.tag_config("header", font=("Segoe UI", 11, "bold"))

root.mainloop()