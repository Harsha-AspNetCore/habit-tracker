# Habit Tracker

Track daily habits and their streaks, in the terminal or in a desktop window.

![The show command with three habits](images/screenshot.png)

## Features

- Add a habit, such as `Walk 30 minutes`
- Check in once a day
- See the current streak of each habit
- Show the last seven days in a colorful table
- Use the desktop app, with best streaks and a seven-day view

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
```

Your habits are saved in `habits.json`, in your home folder.

## Windows executable

```shell
uv run pyinstaller --onefile --windowed --name HabitTracker desktop.py
```

The program is then in `dist\HabitTracker.exe`.

Built with Python and [rich](https://github.com/Textualize/rich).