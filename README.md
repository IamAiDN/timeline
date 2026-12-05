<div align="center">

# Timeline (`tl`)

A lightweight terminal timeline & Gantt chart manager for project timelines.

<img width="682" height="300" alt="Screenshot of tl in terminal" src="https://github.com/user-attachments/assets/38d43918-f4a9-4688-a1ca-af27f9135028" />

</div>

## Requirements

- Python 3.10+
- [Textual](https://textual.textualize.io/)

```bash
pip install -r requirements.txt
```

## Run

```bash
python3 tl.py
```

On first launch there is no project yet — press `n` to create one.

## Keys

| Key | Action |
| :--- | :--- |
| `q` | Quit |
| `space` | Mark the highlighted task done / not done |
| `a` | Add a task |
| `n` | Create a new project |
| `Esc` | Cancel the input box |

## Creating a project

Press `n`, then type the project name followed by its length in **days**:

```text
Game Jam 14
```

That creates a 14-day (336-hour) project. Creating a new project clears the existing task list.

## Adding tasks

Press `a`, then type the task name followed by its duration. Durations are in **days** by default; add `--hours` to use hours instead:

```text
Core Prototype 2
Sound Effects 5 --hours
```

## Reading the view

- The summary box shows the project name, remaining hours, and a bar for the whole project.
- Each task row shows its number, name, allocated hours, done state, and a Gantt bar positioned after the tasks above it.
- Completing a task frees its hours back up in the summary.
- If the tasks add up to more hours than the project length, the summary warns you.

## Data

The timeline is saved to `tl.json` in the directory you run the app from. It is ignored by git.
