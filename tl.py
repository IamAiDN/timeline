import argparse
import json

parser = argparse.ArgumentParser("Description: Line 10 - Not sure what to write so just filling temps to see how it flows this is a long string of around 164 chars")

parser.add_argument("--name", required= False, help= "Name of the project Timeline", metavar="")
parser.add_argument("--length", required= False, help= "Lenght of the Timeline in days",type= float, metavar= "")
parser.add_argument("--task", required= False, help= "Define the task as a string E.G art, use quotations around somthing with spaces", type= str, metavar= "")
parser.add_argument("--duration", required= False, help= "How many hours / days dedicated to a task", type= float, metavar= "")
parser.add_argument("--hours", action="store_true", help= "Treat --duration as hours instead of days")
parser.add_argument("--done", help= "Marks a task complete", type= int)

args = parser.parse_args()

data = {
    "Project Name": args.name,
    "Project Length(Total Hours)": args.length,
    "Tasks": []
}

tasks = {
    "Task": args.task,
    "Hours": args.duration,
    "Done": False
}

def save_timeline(data):
    with open('tl.json', 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent = 4)

def load_timeline():
    with open('tl.json') as f:
        d = json.load(f)
        return d

def display_timeline(data):
    total_hours = sum(t["Hours"] for t in data["Tasks"] if not t["Done"])
    remaining = data["Project Length(Total Hours)"] - total_hours
    bar_width = 25
    how_many_filled_blocks = min(int((total_hours / data["Project Length(Total Hours)"]) * bar_width), bar_width)
    empty_blocks = bar_width - how_many_filled_blocks
    bar = "█" * how_many_filled_blocks + "░" * empty_blocks
    elapsed_hours = 0
    
    print(f"{data['Project Name']}")
    print(f"You have {remaining} hours left out of {data['Project Length(Total Hours)']}")
    print(f"[{bar}]")

    for i, task in enumerate(data["Tasks"], start=1):
        left_empty = int(elapsed_hours / data['Project Length(Total Hours)'] * bar_width)
        raw_blocks = max(1, int((task["Hours"] / data['Project Length(Total Hours)']) * bar_width))
        filled = min(raw_blocks, max(0, bar_width - left_empty))
        right_empty = max(0, bar_width - left_empty - filled)

        task_bar = "░" * left_empty + "█" * filled + "░" * right_empty
        
        if task["Done"] == True:
            status = "[✓]"
        else:
            status = "[ ]"

        elapsed_hours += task["Hours"]
        
        print(f"{[i]} - {task['Task']} - Hours Dedicated: {task['Hours']} - {status}")
        print(f"[{task_bar}]")

    if total_hours > data["Project Length(Total Hours)"]:
        print("Maths is fuckey, you got more hours allocated than you have in total!")

if args.name or args.length:
    if args.length is not None:
        data["Project Length(Total Hours)"] = args.length * 24
    save_timeline(data)

if args.done is not None:
    existing_data = load_timeline()
    existing_data["Tasks"][args.done - 1]["Done"] = True
    save_timeline(existing_data)

if args.task and args.duration is not None:
    if args.hours == True:
        args.duration
    elif args.hours == False:
        args.duration * 24
        tasks["Hours"] = args.duration * 24
    existing_data = load_timeline()
    existing_data["Tasks"].append(tasks)
    save_timeline(existing_data)
elif args.task:
    print("You forgot to assign hours with that task")

display_timeline(load_timeline())
