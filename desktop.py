"""Habit Tracker: the desktop app, built with Tkinter."""

import tkinter as tk
from datetime import date, timedelta
from tkinter import messagebox, ttk

import sv_ttk

from habits import add_habit, best_streak, check_in, current_streak, find_habit
from storage import load_habits, save_habits

habits = load_habits()


def refresh() -> None:
    """Show every habit in the list, with a check mark when it's done today."""
    selected = tree.selection()
    tree.delete(*tree.get_children())
    today = date.today()
    for habit in habits:
        done = "\u2713" if today.isoformat() in habit["check_ins"] else ""
        current = current_streak(habit["check_ins"], today)
        best = best_streak(habit["check_ins"])
        values = (habit["name"], done, current, best)
        tree.insert("", "end", iid=habit["name"], values=values)
    tree.selection_set(selected)
    draw_week()


def draw_week() -> None:
    """Draw the selected habit's last seven days as squares, oldest first."""
    week_canvas.delete("all")
    habit = selected_habit()
    if habit is None:
        return
    start = date.today() - timedelta(days=6)
    for offset in range(7):
        day = start + timedelta(days=offset)
        color = "#047857" if day.isoformat() in habit["check_ins"] else "#e2e8f0"
        x = offset * 40
        week_canvas.create_rectangle(x, 0, x + 30, 30, fill=color, outline="")
        week_canvas.create_text(x + 15, 45, text=day.strftime("%a"), fill="#64748b")


def selected_habit() -> dict | None:
    """Return the habit in the selected row, or None when no row is selected."""
    selected = tree.selection()
    if not selected:
        return None
    return find_habit(habits, selected[0])


def add_clicked() -> None:
    """Add the habit typed in the box, or show why it can't be added."""
    name = name_var.get().strip()
    try:
        habit = add_habit(habits, name)
    except ValueError as error:
        messagebox.showerror("Habit Tracker", str(error))
        return
    save_habits(habits)
    name_var.set("")
    status_var.set(f"Added {habit['name']}.")
    refresh()


def check_in_clicked() -> None:
    """Check in the selected habit for today."""
    habit = selected_habit()
    if habit is None:
        messagebox.showinfo("Habit Tracker", "Select a habit first.")
        return
    check_in(habit, date.today())
    save_habits(habits)
    status_var.set(f"Checked in {habit['name']}.")
    refresh()


def row_double_clicked(event: tk.Event) -> None:
    """Check in the double-clicked habit for today, or undo today's check-in."""
    habit = find_habit(habits, tree.identify_row(event.y))
    if habit is None:
        return
    today = date.today()
    if today.isoformat() in habit["check_ins"]:
        habit["check_ins"].remove(today.isoformat())
        status_var.set(f"Undid today's check-in for {habit['name']}.")
    else:
        check_in(habit, today)
        status_var.set(f"Checked in {habit['name']}.")
    save_habits(habits)
    refresh()


root = tk.Tk()
root.title("Habit Tracker")
sv_ttk.set_theme("light")

name_var = tk.StringVar()
status_var = tk.StringVar(value="Type a new habit, then press Add.")

form = ttk.Frame(root, padding=10)
form.grid(row=0, column=0, sticky="nsew")

ttk.Label(form, text="New habit:").grid(row=0, column=0, sticky="w")
name_entry = ttk.Entry(form, textvariable=name_var, width=30)
name_entry.grid(row=0, column=1, sticky="ew")
name_entry.bind("<Return>", lambda event: add_clicked())
name_entry.focus()
add_button = ttk.Button(form, text="Add", command=add_clicked, style="Accent.TButton")
add_button.grid(row=0, column=2)

tree = ttk.Treeview(
    form,
    columns=("habit", "today", "current", "best"),
    show="headings",
    selectmode="browse",
)
tree.heading("habit", text="Habit")
tree.heading("today", text="Today")
tree.heading("current", text="Current")
tree.heading("best", text="Best")
tree.column("today", width=60, anchor="center")
tree.column("current", width=70, anchor="center")
tree.column("best", width=70, anchor="center")
tree.grid(row=1, column=0, columnspan=3, sticky="nsew")
tree.bind("<Double-1>", row_double_clicked)
tree.bind("<<TreeviewSelect>>", lambda event: draw_week())

ttk.Button(form, text="Check In", command=check_in_clicked).grid(row=2, column=0)
tip = ttk.Label(form, text="Or double-click a habit to check in or undo.")
tip.grid(row=2, column=1, columnspan=2, sticky="w")

week_canvas = tk.Canvas(form, width=270, height=55)
week_canvas.grid(row=3, column=0, columnspan=3, sticky="w")

status_label = ttk.Label(form, textvariable=status_var)
status_label.grid(row=4, column=0, columnspan=3, sticky="w")

for child in form.winfo_children():
    child.grid_configure(padx=5, pady=5)

root.columnconfigure(0, weight=1)
root.rowconfigure(0, weight=1)
form.columnconfigure(1, weight=1)
form.rowconfigure(1, weight=1)

refresh()
root.mainloop()
