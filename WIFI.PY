import subprocess
import tkinter as tk
from tkinter import ttk


def get_wifi_passwords():
    data = (
        subprocess.check_output(["netsh", "wlan", "show", "profiles"])
        .decode("utf-8")
        .split("\n")
    )
    profiles = [i.split(":")[1][1:-1] for i in data if "All User Profile" in i]

    wifi_data = []
    for i in profiles:
        results = (
            subprocess.check_output(
                ["netsh", "wlan", "show", "profile", i, "key=clear"]
            )
            .decode("utf-8")
            .split("\n")
        )
        results = [b.split(":")[1][1:-1] for b in results if "Key Content" in b]
        password = results[0] if results else ""
        wifi_data.append((i, password))
    return wifi_data


# Tkinter UI
root = tk.Tk()
root.title("WiFi Password Viewer")
root.geometry("600x400")
root.configure(bg="#222")

title_label = tk.Label(
    root,
    text="Saved WiFi Profiles & Passwords",
    font=("Arial", 16, "bold"),
    fg="white",
    bg="#222",
)
title_label.pack(pady=10)

# Table
columns = ("WiFi Name", "Password")
tree = ttk.Treeview(root, columns=columns, show="headings", height=15)
tree.heading("WiFi Name", text="WiFi Name")
tree.heading("Password", text="Password")

tree.column("WiFi Name", width=250, anchor="center")
tree.column("Password", width=250, anchor="center")

style = ttk.Style()
style.configure("Treeview", font=("Arial", 12), rowheight=25)
style.configure("Treeview.Heading", font=("Arial", 13, "bold"))

tree.pack(pady=20)

# Insert data
for wifi, pwd in get_wifi_passwords():
    tree.insert("", "end", values=(wifi, pwd))

exit_btn = tk.Button(
    root,
    text="Exit",
    command=root.destroy,
    font=("Arial", 12, "bold"),
    bg="red",
    fg="white",
)
exit_btn.pack(pady=10)

root.mainloop()
