<div align="center">

# Timeline (`tl`)

A lightweight CLI timeline & Gantt chart manager for project timelines.

<img width="682" height="300" alt="Screenshot of tl in terminal" src="https://github.com/user-attachments/assets/38d43918-f4a9-4688-a1ca-af27f9135028" />

</div>

## Commands & Flags

| Flag | Argument | Description |
| :--- | :--- | :--- |
| `--name` | `<text>` | Sets the name of the project timeline. |
| `--length` | `<days>` | Sets the total project length in **days** (automatically converted to hours). |
| `--task` | `<text>` | Adds a new task to the timeline (wrap multi-word names in quotes). |
| `--duration` | `<number>` | Sets how long the task takes (defaults to **days** unless `--hours` is passed). |
| `--hours` | *(none)* | Treats `--duration` as **hours** instead of days. |
| `--done` | `<number>` | Marks the task at the given list number complete and frees up its allocated hours. |
| `-h`, `--help` | *(none)* | Displays the built-in CLI help menu. |

## Usage Examples

**1. Create a new project timeline (e.g., 14 days):**
```bash
python3 tl.py --name "Game Jam" --length 14
```

**2. Add tasks in days or hours:**
```bash
# Add a 2-day task
python3 tl.py --task "Core Prototype" --duration 2

# Add a 5-hour task
python3 tl.py --task "Sound Effects" --duration 5 --hours
```

**3. View the current timeline & Gantt chart:**
```bash
python3 tl.py
```

**4. Mark a task complete by its number:**
```bash
python3 tl.py --done 1
```
