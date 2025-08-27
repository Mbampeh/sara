import tkinter as tk
from tkinter import messagebox, Menu
import csv
import os
def save_contact():
    full_name = entry_name.get()
    email = entry_email.get()
    phone = entry_phone.get()
    address = entry_address.get()
    if not full_name or not email or not phone or not address:
        messagebox.showwarning("Input Error", "All fields must be filled out.")
        return
    file_exists = os.path.isfile('contacts.csv')
    
    with open('contacts.csv', mode='a', newline='') as file:
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Full Name", "Email Address", "Phone Number", "Address"])
        writer.writerow([full_name, email, phone, address])
    clear_fields()
    messagebox.showinfo("Success", "Contact saved successfully!")
def clear_fields():
    entry_name.delete(0, tk.END)
    entry_email.delete(0, tk.END)
    entry_phone.delete(0, tk.END)
    entry_address.delete(0, tk.END)
def exit_app():
    root.quit()
def view_contacts():
    try:
        os.startfile('contacts.csv')
    except Exception as e:
        messagebox.showerror("Error", f"Could not open contacts.csv: {e}")
root = tk.Tk()
root.title("Contact Form")
root.geometry("400x300")
root.configure(bg="#f0f0f0")
menu_bar = Menu(root)
root.config(menu=menu_bar)
file_menu = Menu(menu_bar, tearoff=0)
file_menu.add_command(label="View Contacts", command=view_contacts)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=exit_app)
menu_bar.add_cascade(label="File", menu=file_menu)
tk.Label(root, text="Full Name", bg="#f0f0f0").pack(pady=5)
entry_name = tk.Entry(root, width=40)
entry_name.pack(pady=5)

tk.Label(root, text="Email Address", bg="#f0f0f0").pack(pady=5)
entry_email = tk.Entry(root, width=40)
entry_email.pack(pady=5)

tk.Label(root, text="Phone Number", bg="#f0f0f0").pack(pady=5)
entry_phone = tk.Entry(root, width=40)
entry_phone.pack(pady=5)

tk.Label(root, text="Address", bg="#f0f0f0").pack(pady=5)
entry_address = tk.Entry(root, width=40)
entry_address.pack(pady=5)
button_frame = tk.Frame(root, bg="#f0f0f0")
button_frame.pack(pady=20)

btn_submit = tk.Button(button_frame, text="Submit", command=save_contact)
btn_submit.pack(side=tk.LEFT, padx=10)

btn_clear = tk.Button(button_frame, text="Clear", command=clear_fields)
btn_clear.pack(side=tk.LEFT, padx=10)
root.mainloop()