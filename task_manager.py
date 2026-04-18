#!/usr/bin/env python3
"""
Task Manager CLI - A command-line task management application.
Inspired by tools like Jira for tracking tasks with priorities and statuses.
"""

import json
import os
import sys
from datetime import datetime


DATA_FILE = "tasks.json"


def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        return json.load(f)


def save_tasks(tasks):
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def generate_id(tasks):
    if not tasks:
        return 1
    return max(t["id"] for t in tasks) + 1


def add_task(title, description="", priority="medium"):
    tasks = load_tasks()
    task = {
        "id": generate_id(tasks),
        "title": title,
        "description": description,
        "priority": priority.lower(),
        "status": "todo",
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "updated_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"[+] Task #{task['id']} added: '{title}' [{priority.upper()}]")


def list_tasks(filter_status=None, filter_priority=None):
    tasks = load_tasks()
    if not tasks:
        print("No tasks found. Add one with: add <title>")
        return

    if filter_status:
        tasks = [t for t in tasks if t["status"] == filter_status]
    if filter_priority:
        tasks = [t for t in tasks if t["priority"] == filter_priority]

    priority_order = {"high": 0, "medium": 1, "low": 2}
    tasks.sort(key=lambda t: priority_order.get(t["priority"], 1))

    print(f"\n{'ID':<5} {'TITLE':<30} {'PRIORITY':<10} {'STATUS':<12} {'CREATED':<17}")
    print("-" * 78)
    for t in tasks:
        priority_symbol = {"high": "!!!", "medium": "! ", "low": "  "}.get(t["priority"], "  ")
        print(f"#{t['id']:<4} {t['title']:<30} {priority_symbol}{t['priority']:<8} {t['status']:<12} {t['created_at']}")
    print(f"\nTotal: {len(tasks)} task(s)")


def update_status(task_id, new_status):
    valid_statuses = ["todo", "in-progress", "done", "blocked"]
    if new_status not in valid_statuses:
        print(f"[-] Invalid status. Choose from: {', '.join(valid_statuses)}")
        return

    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            old_status = task["status"]
            task["status"] = new_status
            task["updated_at"] = datetime.now().strftime("%Y-%m-%d %H:%M")
            save_tasks(tasks)
            print(f"[✓] Task #{task_id} status: '{old_status}' → '{new_status}'")
            return
    print(f"[-] Task #{task_id} not found.")


def delete_task(task_id):
    tasks = load_tasks()
    original_len = len(tasks)
    tasks = [t for t in tasks if t["id"] != task_id]
    if len(tasks) == original_len:
        print(f"[-] Task #{task_id} not found.")
        return
    save_tasks(tasks)
    print(f"[✓] Task #{task_id} deleted.")


def view_task(task_id):
    tasks = load_tasks()
    for task in tasks:
        if task["id"] == task_id:
            print(f"\n{'='*40}")
            print(f"  Task #{task['id']}: {task['title']}")
            print(f"{'='*40}")
            print(f"  Description : {task['description'] or '(none)'}")
            print(f"  Priority    : {task['priority'].upper()}")
            print(f"  Status      : {task['status']}")
            print(f"  Created     : {task['created_at']}")
            print(f"  Updated     : {task['updated_at']}")
            print(f"{'='*40}\n")
            return
    print(f"[-] Task #{task_id} not found.")


def print_help():
    print("""
Task Manager CLI — Commands:
  add <title> [description] [priority]   Add a new task (priority: high/medium/low)
  list                                   List all tasks
  list --status <status>                 Filter by status (todo/in-progress/done/blocked)
  list --priority <priority>             Filter by priority (high/medium/low)
  view <id>                              View task details
  update <id> <status>                   Update task status
  delete <id>                            Delete a task
  help                                   Show this help message

Examples:
  python task_manager.py add "Fix login bug" "Auth module broken" high
  python task_manager.py list --status todo
  python task_manager.py update 1 in-progress
  python task_manager.py delete 2
""")


def main():
    args = sys.argv[1:]
    if not args or args[0] == "help":
        print_help()
        return

    command = args[0]

    if command == "add":
        if len(args) < 2:
            print("Usage: add <title> [description] [priority]")
            return
        title = args[1]
        description = args[2] if len(args) > 2 else ""
        priority = args[3] if len(args) > 3 else "medium"
        add_task(title, description, priority)

    elif command == "list":
        status = None
        priority = None
        if "--status" in args:
            idx = args.index("--status")
            status = args[idx + 1] if idx + 1 < len(args) else None
        if "--priority" in args:
            idx = args.index("--priority")
            priority = args[idx + 1] if idx + 1 < len(args) else None
        list_tasks(status, priority)

    elif command == "view":
        if len(args) < 2:
            print("Usage: view <id>")
            return
        view_task(int(args[1]))

    elif command == "update":
        if len(args) < 3:
            print("Usage: update <id> <status>")
            return
        update_status(int(args[1]), args[2])

    elif command == "delete":
        if len(args) < 2:
            print("Usage: delete <id>")
            return
        delete_task(int(args[1]))

    else:
        print(f"Unknown command: '{command}'. Run 'help' for usage.")


if __name__ == "__main__":
    main()
