from tkinter import Tk, Label, Entry, Button, StringVar
from tkinter import ttk, messagebox
import pyperclip
import random
import string

from manager import add_password, view_passwords, delete_password, search_password

# --- Functions ---

# Move focus on Enter
def focus_next(event, next_widget):
    next_widget.focus_set()

# Save password (with encryption handled in manager.py)
def save_password():
    website = website_var.get()
    username = username_var.get()
    password = password_var.get()

    if website and username and password:
        add_password(website, username, password)
        show_passwords()
        website_var.set("")
        username_var.set("")
        password_var.set("")
        website_entry.focus()
    else:
        messagebox.showwarning("Input Error", "Please fill all fields")

# Show all passwords in table
def show_passwords():
    for row in tree.get_children():
        tree.delete(row)
    rows = view_passwords()
    for row in rows:
        tree.insert("", "end", values=row)

# Delete selected row
def delete_selected():
    selected = tree.selection()
    if selected:
        website = tree.item(selected[0])['values'][0]
        if messagebox.askyesno("Confirm Delete", f"Delete {website}?"):
            delete_password(website)
            show_passwords()

# Search passwords by website
def search_gui_password():
    website = search_var.get()
    for row in tree.get_children():
        tree.delete(row)
    if website:
        rows = search_password(website)
        for row in rows:
            tree.insert("", "end", values=row)

# Copy selected password to clipboard
def copy_password():
    selected = tree.selection()
    if selected:
        password = tree.item(selected[0])['values'][2]  # 3rd column
        pyperclip.copy(password)
        messagebox.showinfo("Copied", "Password copied to clipboard!")

# Generate strong password
def generate_password(length=12):
    chars = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(chars) for _ in range(length))
    password_var.set(password)

# --- Main Window ---
root = Tk()
root.title("Professional Password Manager")
root.geometry("800x600")
root.resizable(False, False)
root.configure(bg="#2b2b2b")  # Dark theme

# --- Variables ---
website_var = StringVar()
username_var = StringVar()
password_var = StringVar()
search_var = StringVar()

# --- Labels and Entries ---
Label(root, text="Website", bg="#2b2b2b", fg="#ffffff", font=("Arial", 12, "bold")).grid(row=0, column=0, pady=5, padx=5, sticky="w")
website_entry = Entry(root, textvariable=website_var, width=40)
website_entry.grid(row=0, column=1, pady=5, padx=5)
website_entry.focus()

Label(root, text="Username", bg="#2b2b2b", fg="#ffffff", font=("Arial", 12, "bold")).grid(row=1, column=0, pady=5, padx=5, sticky="w")
username_entry = Entry(root, textvariable=username_var, width=40)
username_entry.grid(row=1, column=1, pady=5, padx=5)

Label(root, text="Password", bg="#2b2b2b", fg="#ffffff", font=("Arial", 12, "bold")).grid(row=2, column=0, pady=5, padx=5, sticky="w")
password_entry = Entry(root, textvariable=password_var, width=40)
password_entry.grid(row=2, column=1, pady=5, padx=5)

# --- Bind Enter key to move focus ---
website_entry.bind("<Return>", lambda e: focus_next(e, username_entry))
username_entry.bind("<Return>", lambda e: focus_next(e, password_entry))
password_entry.bind("<Return>", lambda e: save_password())

# --- Buttons ---
Button(root, text="Add Password", bg="#4caf50", fg="#ffffff", width=15, command=save_password).grid(row=3, column=0, pady=10)
Button(root, text="Generate Password", bg="#2196f3", fg="#ffffff", width=15, command=generate_password).grid(row=3, column=1, pady=10)
Button(root, text="Delete Selected", bg="#f44336", fg="#ffffff", width=15, command=delete_selected).grid(row=4, column=0, pady=5)
Button(root, text="Copy Password", bg="#ff9800", fg="#ffffff", width=15, command=copy_password).grid(row=4, column=1, pady=5)

# --- Search ---
Label(root, text="Search Website", bg="#2b2b2b", fg="#ffffff", font=("Arial", 12, "bold")).grid(row=5, column=0, pady=5, padx=5, sticky="w")
search_entry = Entry(root, textvariable=search_var, width=40)
search_entry.grid(row=5, column=1, pady=5, padx=5)
Button(root, text="Search", bg="#9c27b0", fg="#ffffff", width=15, command=search_gui_password).grid(row=5, column=2, padx=5)

# --- Treeview Table ---
tree = ttk.Treeview(root, columns=("Website", "Username", "Password"), show="headings", height=15)
tree.heading("Website", text="Website")
tree.heading("Username", text="Username")
tree.heading("Password", text="Password")
tree.column("Website", width=200)
tree.column("Username", width=200)
tree.column("Password", width=200)
tree.grid(row=6, column=0, columnspan=3, pady=10, padx=10)

# Scrollbar
scrollbar = ttk.Scrollbar(root, orient="vertical", command=tree.yview)
tree.configure(yscroll=scrollbar.set)
scrollbar.grid(row=6, column=3, sticky="ns")

# --- Initialize Table ---
show_passwords()

# --- Run App ---
root.mainloop()