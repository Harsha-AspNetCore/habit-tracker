# Habit Tracker

Track daily habits and their streaks from the terminal.

![The show command with three habits](images/screenshot.png)

## Features

- Add a habit, such as `Walk 30 minutes`
- Check in once a day
- See the current streak of each habit
- Show the last seven days in a colorful table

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
```

Built with Python and [rich](https://github.com/Textualize/rich).