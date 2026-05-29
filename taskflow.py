import tkinter as tk
from tkinter import messagebox

# ----------------------------
# TaskFlow App
# ----------------------------

tasks = []

def add_task():
    task = entry.get()
    priority = priority_var.get()

    if task == "":
        messagebox.showwarning("Input Error", "Please enter a task")
        return

    full_task = f"{task} ({priority})"
    tasks.append(full_task)

    listbox.insert(tk.END, full_task)
    entry.delete(0, tk.END)

def delete_task():
    selected = listbox.curselection()

    if not selected:
        messagebox.showwarning("Delete Error", "Select a task first")
        return

    index = selected[0]
    listbox.delete(index)
    tasks.pop(index)

def mark_done():
    selected = listbox.curselection()

    if not selected:
        messagebox.showwarning("Select Error", "Select a task first")
        return

    index = selected[0]
    task = listbox.get(index)

    listbox.delete(index)
    listbox.insert(index, "✔ " + task)

# ----------------------------
# UI Setup
# ----------------------------

root = tk.Tk()
root.title("TaskFlow")
root.geometry("400x500")

# Entry
entry = tk.Entry(root, width=30)
entry.pack(pady=10)

# Priority
priority_var = tk.StringVar(value="Low")
priority_menu = tk.OptionMenu(root, priority_var, "Low", "Medium", "High")
priority_menu.pack()

# Buttons
tk.Button(root, text="Add Task", command=add_task).pack(pady=5)
tk.Button(root, text="Mark Done", command=mark_done).pack(pady=5)
tk.Button(root, text="Delete Task", command=delete_task).pack(pady=5)

# Listbox
listbox = tk.Listbox(root, width=50, height=15)
listbox.pack(pady=10)

# Run app
root.mainloop()
