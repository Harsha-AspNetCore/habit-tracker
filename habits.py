"""Habit Tracker: track daily habits and their streaks."""

import sys
from datetime import date, timedelta

from rich.console import Console
from rich.panel import Panel
from rich.table import Table

from storage import load_habits, save_habits

DONE = "[green]\u2713[/green]"  # a green check mark
MISSED = "[dim]\u00b7[/dim]"  # a dim middle dot


def find_habit(habits: list[dict], name: str) -> dict | None:
    """Return the habit with this name, in any letter case, or None."""
    for habit in habits:
        if habit["name"].lower() == name.lower():
            return habit
    return None


def add_habit(habits: list[dict], name: str) -> dict:
    """Add a new habit with no check-ins, and return it."""
    if not name:
        raise ValueError("Type a name for the habit.")
    if find_habit(habits, name) is not None:
        raise ValueError(f"{name} is already a habit.")
    habit = {"name": name, "check_ins": []}
    habits.append(habit)
    return habit


def check_in(habit: dict, today: date) -> None:
    """Add today's date to the habit's check-ins, only once."""
    day = today.isoformat()
    if day not in habit["check_ins"]:
        habit["check_ins"].append(day)


def current_streak(check_ins: list[str], today: date) -> int:
    """Count the days in a row with a check-in, up to today or yesterday."""
    days = {date.fromisoformat(text) for text in check_ins}
    day = today if today in days else today - timedelta(days=1)
    streak = 0
    while day in days:
        streak += 1
        day -= timedelta(days=1)
    return streak


def best_streak(check_ins: list[str]) -> int:
    """Return the longest number of days in a row with a check-in."""
    days = {date.fromisoformat(text) for text in check_ins}
    best = 0
    for start in days:
        if start - timedelta(days=1) in days:
            continue
        length = 0
        day = start
        while day in days:
            length += 1
            day += timedelta(days=1)
        best = max(best, length)
    return best


def last_seven_days(check_ins: list[str], today: date) -> str:
    """Return the last seven days, oldest first, as check marks and dots."""
    start = today - timedelta(days=6)
    marks = []
    for offset in range(7):
        day = start + timedelta(days=offset)
        if day.isoformat() in check_ins:
            marks.append(DONE)
        else:
            marks.append(MISSED)
    return " ".join(marks)


def show_habits(habits: list[dict], today: date) -> None:
    """Print every habit with its streak and its last seven days."""
    table = Table(header_style="bold green", border_style="dim")
    table.add_column("Habit")
    table.add_column("Streak", justify="right")
    table.add_column("Last 7 days")
    for habit in habits:
        streak = current_streak(habit["check_ins"], today)
        color = "green" if streak > 0 else "red"
        week = last_seven_days(habit["check_ins"], today)
        table.add_row(habit["name"], f"[{color}]{streak}[/{color}]", week)
    title = today.strftime("%A, %B %d")
    Console().print(Panel.fit(table, title=title, border_style="green"))


def main() -> None:
    """Run one command from the terminal, such as: add Walk 30 minutes."""
    habits = load_habits()
    today = date.today()
    command = sys.argv[1] if len(sys.argv) > 1 else ""
    name = " ".join(sys.argv[2:])
    match command:
        case "add":
            try:
                habit = add_habit(habits, name)
            except ValueError as error:
                print(error)
                return
            save_habits(habits)
            print(f"Added {habit['name']}.")
        case "check":
            habit = find_habit(habits, name)
            if habit is None:
                print(f"No habit named {name}. To add it, type: add {name}")
                return
            check_in(habit, today)
            save_habits(habits)
            print(f"Checked in {habit['name']} for {today.isoformat()}.")
            streak = current_streak(habit["check_ins"], today)
            unit = "day" if streak == 1 else "days"
            print(f"Current streak: {streak} {unit}")
        case "show":
            show_habits(habits, today)
        case _:
            print("Commands: add NAME, check NAME, show")
            print("Example: uv run habits.py add Walk 30 minutes")
            print("Then: uv run habits.py check Walk 30 minutes")


if __name__ == "__main__":
    main()
