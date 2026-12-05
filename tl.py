import json
import os

from textual.theme import Theme
from textual.app import App, ComposeResult
from textual.widgets import Header, Footer, Static, ListView, ListItem, Label, Input

WISTERIA = Theme(
    name="wisteria", primary="#9d7cd8", accent="#9d7cd8", secondary="#89b4fa",
    success="#95c799", warning="#dfb58e", error="#eb6f92",
    foreground="#e6e1f0", background="#181622", surface="#221f30",
    variables={"border": "#332e45", "border-blurred": "#332e45",
               "text-muted": "#c9c3d6", "text-disabled": "#6e6885",
               "block-cursor-background": "#332e45",
               "block-cursor-blurred-background": "#332e45",
               "block-cursor-foreground": "#e6e1f0"})

def save_timeline(data):
    tmp = "tl.json.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4)
    os.replace(tmp, "tl.json")

def load_timeline():
    try:
        with open("tl.json", encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        return None
    except (json.JSONDecodeError, UnicodeDecodeError):
        os.replace("tl.json", "tl.json.broken")
        return None

class TimelineApp(App):
    BINDINGS = [
        ("q", "quit", "Quit"),
        ("space", "toggle_selected", "Toggle Done"),
        ("a", "add_task", "Add Task"),
        ("n", "new_project", "New Project"),
        ("escape", "cancel_input", "Cancel")
    ]
    CSS = """
        #summary {
            border: solid $accent;
            border-title-align: center;
            text-align: center;
            padding: 1 2;
            height: auto;
            background: $surface;
            color: $text-muted;
        }

        #tasks {
            border: solid $border;
            padding: 1 2;
            height: 1fr;
            background: $surface; 
        }

        #tasks > ListItem {
            color: $text-muted;
        }

        #new_task {
            display: none;
        }
    """

    def compose(self) -> ComposeResult:
        yield Header()
        yield Static("Summary goes here", id="summary")
        yield ListView(id="tasks")
        yield Input(placeholder="Task Name, duration in days (add --hours for hours)", id="new_task")
        yield Footer()

    def update_view(self):
        data = load_timeline()
        length = (data or {}).get("Project Length(Total Hours)") or 0
        if not data or length <= 0:
            summary_text = f"You currently have no project - press n to create one"
            summary = self.query_one("#summary", Static)
            summary.border_title = "No Project"
            summary.update(summary_text)
            return
        total_hours = sum(t["Hours"] for t in data["Tasks"] if not t["Done"])
        remaining = data["Project Length(Total Hours)"] - total_hours
        bar_width = max(10, self.size.width - 10)
        how_many_filled_blocks = min(int((total_hours / data["Project Length(Total Hours)"]) * bar_width), bar_width)
        empty_blocks = bar_width - how_many_filled_blocks
        bar = f"[$accent]{'█' * how_many_filled_blocks}[/][$border]{'░' * empty_blocks}[/]"
        self.query_one("#summary", Static).border_title = data["Project Name"]
        summary_text = f"You Have {remaining} hours left out of {data['Project Length(Total Hours)']}\n\n\\[{bar}]"
        if total_hours > data["Project Length(Total Hours)"]:
            summary_text += "\nMaths is fuckey, you got more hours allocated than you have in total!"
        self.query_one("#summary", Static).update(summary_text)

        elapsed_hours = 0
        task_list = self.query_one("#tasks", ListView)
        prev = task_list.index
        task_list.clear()
        for i, task in enumerate(data["Tasks"], start=1):
            left_empty = min(int(elapsed_hours / data['Project Length(Total Hours)'] * bar_width), bar_width)
            raw_blocks = max(1, int((task["Hours"] / data['Project Length(Total Hours)']) * bar_width))
            filled = min(raw_blocks, max(0, bar_width - left_empty))
            right_empty = max(0, bar_width - left_empty - filled)

            task_bar = (f"[$border]{'░' * left_empty}[/]"
                                    f"[$accent]{'█' * filled}[/]"
                                    f"[$border]{'░' * right_empty}[/]")
            status = "[✓]" if task["Done"] else "[ ]"
            elapsed_hours += task["Hours"]

            row_text = f"{i} - {task['Task']} - Hours Dedicated: {task['Hours']} - {status}\n\\[{task_bar}]"
            task_list.append(ListItem(Label(row_text)))
        if data["Tasks"]:
            self.call_after_refresh(setattr, task_list, "index", min(prev or 0, len(data["Tasks"]) - 1))
            
    def action_toggle_selected(self):
        existing_data = load_timeline()
        if not existing_data:
            return
        task_list = self.query_one("#tasks", ListView)
        idx = task_list.index
        if idx is not None:
            existing_data["Tasks"][idx]["Done"] = not existing_data["Tasks"][idx]["Done"]
            save_timeline(existing_data)
            self.update_view()
            self.call_after_refresh(setattr, task_list, "index", idx)

    def action_add_task(self):
        self.input_mode = "task"
        box = self.query_one("#new_task", Input)
        box.placeholder = "Task Name, duration in days (add --hours for hours)"
        box.display = True
        box.focus()

    def action_new_project(self):
        if load_timeline():
            self.input_mode = "confirm"
            box = self.query_one("#new_task", Input)
            box.placeholder = "Type y and press Enter to replace the project (Esc cancels)"
            box.value = ""
            box.display = True
            box.focus()
        else:
            self.start_project_input()

    def start_project_input(self):
        self.input_mode = "project"
        box = self.query_one("#new_task", Input)
        box.placeholder = "Project Name, length in days (e.g. Game Jam 14)"
        box.value = ""
        box.display = True
        box.focus()

    def action_cancel_input(self):
        box = self.query_one("#new_task", Input)
        box.value = ""
        box.display = False
        self.query_one("#tasks", ListView).focus()

    def on_input_submitted(self, event: Input.Submitted):
        mode = getattr(self, "input_mode", "task")
        text = event.value.strip()
        if mode == "confirm":
            if text.lower() == "y":
                self.start_project_input()
            else:
                event.input.value = ""
                event.input.display = False
                self.query_one("#tasks", ListView).focus()
            return
        is_project = mode == "project"
        is_hours = "--hours" in text
        text = text.replace("--hours", "").strip()
        try:
            name, dur = text.replace(",", " ").rsplit(" ", 1)
            val = float(dur.strip())
            if val <= 0:
                msg = "Project length must be more than zero, e.g 'Project title 14'" if is_project else "Duration must be greater than zero"
                self.notify(msg, severity="warning")
                return
            if is_project:
                new_data = {
                    "Project Name": name.strip(),
                    "Project Length(Total Hours)": val * 24,
                    "Tasks": []
                }
                save_timeline(new_data)
            else:
                hours = val if is_hours else val * 24
                existing_data = load_timeline()
                if not existing_data:
                    self.notify("No project yet - Press Esc, then n", severity="warning")
                    return
                existing_data["Tasks"].append({"Task": name.strip(), "Hours": hours, "Done": False})
                save_timeline(existing_data)
            self.update_view()
        except ValueError:
            msg = "Enter a project name and days, e.g. 'Project title 14'" if is_project else "Finish with a number, like 'Test 2' (add --hours for hours)"
            self.notify(msg, severity="warning")
            return
        event.input.value = ""
        event.input.display = False
        self.query_one("#tasks", ListView).focus()

    def on_mount(self):
        self.register_theme(WISTERIA)
        self.theme = "wisteria"
        self.update_view()

    def on_resize(self):
        self.update_view()

if __name__ == "__main__":
    TimelineApp().run()
