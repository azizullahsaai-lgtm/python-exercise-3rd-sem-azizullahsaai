import tkinter as tk
from tkinter import messagebox


def save_profile():
    name = name_entry.get()
    student_id = id_entry.get()
    email = email_entry.get()
    phone = phone_entry.get()
    address = address_text.get("1.0", tk.END).strip()

    if name == "" or student_id == "" or email == "" or phone == "" or address == "":
        status_label.config(text="Please fill in all fields.")
    else:
        status_label.config(text="Profile saved successfully!")
        messagebox.showinfo("Success", "Profile saved successfully!")


def clear_form():
    name_entry.delete(0, tk.END)
    student_id_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    address_text.delete("1.0", tk.END)

    status_label.config(text="Form cleared.")


# Main window
root = tk.Tk()
root.title("Student Profile")
root.geometry("500x450")


# Header
header_frame = tk.Frame(root)
header_frame.pack(pady=20)

title_label = tk.Label(
    header_frame,
    text="Student Profile Form",
    font=("Arial", 20, "bold")
)
title_label.pack()


# Form
form_frame = tk.Frame(root)
form_frame.pack(pady=10)


# Full Name
tk.Label(form_frame, text="Full Name:").grid(
    row=0, column=0, padx=10, pady=8, sticky="w"
)

name_entry = tk.Entry(form_frame, width=35)
name_entry.grid(
    row=0, column=1, padx=10, pady=8
)


# Student ID
tk.Label(form_frame, text="Student ID:").grid(
    row=1, column=0, padx=10, pady=8, sticky="w"
)

student_id_entry = tk.Entry(form_frame, width=35)
student_id_entry.grid(
    row=1, column=1, padx=10, pady=8
)


# Email
tk.Label(form_frame, text="Email:").grid(
    row=2, column=0, padx=10, pady=8, sticky="w"
)

email_entry = tk.Entry(form_frame, width=35)
email_entry.grid(
    row=2, column=1, padx=10, pady=8
)


# Phone
tk.Label(form_frame, text="Phone:").grid(
    row=3, column=0, padx=10, pady=8, sticky="w"
)

phone_entry = tk.Entry(form_frame, width=35)
phone_entry.grid(
    row=3, column=1, padx=10, pady=8
)


# Address
tk.Label(form_frame, text="Address:").grid(
    row=4, column=0, padx=10, pady=8, sticky="nw"
)

address_text = tk.Text(
    form_frame,
    width=35,
    height=5
)
address_text.grid(
    row=4, column=1, padx=10, pady=8
)


# Buttons
actions_frame = tk.Frame(root)
actions_frame.pack(pady=15)

save_button = tk.Button(
    actions_frame,
    text="Save",
    width=12,
    command=save_profile
)
save_button.pack(side="left", padx=5)

clear_button = tk.Button(
    actions_frame,
    text="Clear",
    width=12,
    command=clear_form
)
clear_button.pack(side="left", padx=5)


# Status
status_label = tk.Label(
    root,
    text="Ready"
)
status_label.pack(pady=10)


# Start
root.mainloop()