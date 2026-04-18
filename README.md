# 📋 Task Manager CLI

A lightweight command-line task management tool built with Python — inspired by enterprise project tracking tools like Jira. Supports full CRUD operations, priority levels, status tracking, and persistent local storage via JSON.

---

## 🚀 Features

- ✅ Add tasks with title, description, and priority (high / medium / low)
- 📄 List all tasks sorted by priority
- 🔍 Filter tasks by status or priority
- 🔄 Update task status (todo → in-progress → done / blocked)
- 🗑️ Delete tasks
- 💾 Persistent storage using a local JSON file
- 📅 Timestamps for created and last-updated

---

## 🛠️ Tech Stack

- **Language**: Python 3
- **Storage**: JSON (file-based persistence)
- **Libraries**: Standard library only (`json`, `os`, `sys`, `datetime`)

---

## ⚙️ Installation & Setup

```bash
# Clone the repository
git clone https://github.com/mehzaayesh-alt/task-manager-cli.git
cd task-manager-cli

# Run directly (no dependencies needed)
python task_manager.py help
```

---

## 📖 Usage

```bash
# Add a task
python task_manager.py add "Fix login bug" "Auth module is broken" high

# List all tasks
python task_manager.py list

# Filter by status
python task_manager.py list --status todo

# Filter by priority
python task_manager.py list --priority high

# View task details
python task_manager.py view 1

# Update task status
python task_manager.py update 1 in-progress

# Delete a task
python task_manager.py delete 2
```

---

## 📊 Task Statuses

| Status | Description |
|--------|-------------|
| `todo` | Not yet started |
| `in-progress` | Currently being worked on |
| `done` | Completed |
| `blocked` | Waiting on something external |

---

## 📁 Project Structure

```
task-manager-cli/
├── task_manager.py   # Main application
├── tasks.json        # Auto-generated data file (gitignored)
└── README.md
```

---

## 💡 Future Improvements

- [ ] Due date support
- [ ] Assignee field
- [ ] Export to CSV
- [ ] Colored terminal output with `rich` library
- [ ] Web API wrapper using Flask

---

## 👤 Author

**Mehzaayesh** — [@mehzaayesh-alt](https://github.com/mehzaayesh-alt)

---

## 📄 License

MIT License
