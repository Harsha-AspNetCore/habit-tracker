# Habit Tracker

Track daily habits and their streaks, in the terminal, in a desktop window or in the browser.

![The show command with three habits](images/screenshot.png)

## Features

- Add a habit, such as `Walk 30 minutes`
- Check in once a day
- See the current streak of each habit
- Show the last seven days in a colorful table
- Use the desktop app, with best streaks and a seven-day view
- Use the web app, with streak cards and a 30-day chart

## Try it online

[Open the web app](https://harsha-habits.streamlit.app). It's a demo: every visitor shares its habits, and it starts empty again whenever it restarts.

## Installation

You need [uv](https://docs.astral.sh/uv/) and [Git](https://git-scm.com/).

```shell
git clone https://github.com/Harsha-AspNetCore/habit-tracker.git
cd habit-tracker
uv sync
```

## Usage

```shell
uv run habits.py add Walk 30 minutes
uv run habits.py check Walk 30 minutes
uv run habits.py show
uv run desktop.py
uv run streamlit run web.py
```

Your habits are saved in `habits.json`, in your home folder.

## Windows executable

```shell
uv run pyinstaller --onefile --windowed --name HabitTracker desktop.py
```

The program is then in `dist\HabitTracker.exe`.

Built with Python, [rich](https://github.com/Textualize/rich) and [Streamlit](https://streamlit.io/).