"""Habit Tracker: the web app, built with Streamlit."""

from datetime import date, timedelta

import streamlit as st

from habits import add_habit, best_streak, check_in, current_streak
from storage import load_habits, save_habits

st.set_page_config(page_title="Habit Tracker", page_icon=":material/task_alt:")
st.title("Habit Tracker")
today = date.today()
st.caption(today.strftime("%A, %B %d"))

if "habits" not in st.session_state:
    st.session_state.habits = load_habits()
habits = st.session_state.habits

with st.form("new_habit", clear_on_submit=True):
    name = st.text_input("New habit")
    added = st.form_submit_button("Add")

if added:
    try:
        habit = add_habit(habits, name.strip())
    except ValueError as error:
        st.error(str(error))
    else:
        save_habits(habits)
        st.success(f"Added {habit['name']}.")

st.subheader("Today")
for habit in habits:
    was_done = today.isoformat() in habit["check_ins"]
    done = st.checkbox(habit["name"], value=was_done, key=habit["name"])
    if done and not was_done:
        check_in(habit, today)
        save_habits(habits)
        st.success(f"Checked in {habit['name']}.")
    elif was_done and not done:
        habit["check_ins"].remove(today.isoformat())
        save_habits(habits)
        st.info(f"Undid today's check-in for {habit['name']}.")

st.subheader("Streaks")
for habit in habits:
    name_column, current_column, best_column = st.columns(
        3, vertical_alignment="center"
    )
    name_column.write(habit["name"])
    current = current_streak(habit["check_ins"], today)
    best = best_streak(habit["check_ins"])
    current_column.metric("Current streak", current, border=True)
    best_column.metric("Best streak", best, border=True)

st.subheader("Check-ins, last 30 days")
start = today - timedelta(days=29)
days = [(start + timedelta(days=offset)).isoformat() for offset in range(30)]
counts = [sum(day in habit["check_ins"] for habit in habits) for day in days]
st.bar_chart({"Day": days, "Check-ins": counts}, x="Day", y="Check-ins")
