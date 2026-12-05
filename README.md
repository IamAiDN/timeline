<div align="center">

# Timeline (`tl`)

A lightweight terminal timeline & Gantt chart manager for project timelines.

<img width="1856" height="1037" alt="image" src="https://github.com/user-attachments/assets/0c2511fd-f77e-47ff-a36d-d1b347bbe807" />
<img width="1860" height="1039" alt="image" src="https://github.com/user-attachments/assets/095cf49c-9148-46d6-a110-b45dd3858f21" />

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


## Known limitations
- The timeline is stored in `tl.json` in the directory you launch from - run the app from the same folder each time.
- Only run one instance at a time. There is no file locking, so two windows would overwrite each other on save.
- There is no undo. Creating a new project asks for confirmation because it clears the task list.
- Durations are in hours only; there are no calander dates or working-day calculations.

## Troubleshooting
- **The app starts empty even though `tl.json` exists.** the file wasn't valid JSON. The app renamed it to `tl.json.broken` and started fresh; fix the file and rename it back.
- **A `tl.json.tmp` file appears.** A save was interrupted. Your real `tl.json` still holds the last good version - just delete the `.tmp` file.
