# Todo CLI — Spec-Driven Development (Phase I)

This project is a command-line Todo application built using Spec-Driven Development principles as part of a hackathon challenge.

## Objective

Demonstrate how clear specifications can drive correct and maintainable software without manual code editing.

## Features (Phase I)

- Add tasks
- View all tasks
- Update tasks
- Delete tasks
- Mark tasks complete or incomplete
- In-memory storage only

## Project Structure

```
.
├── constitution.md
├── specs/
│   └── phase1-task-crud.md
├── specs-history/
│   └── v1.md
├── src/
│   ├── task.py
│   ├── task_manager.py
│   └── user_interface.py
└── README.md
```

## How to Run

```bash
python main.py
```

## Development Methodology

- All behavior defined in written specifications
- Code generated via Claude Code
- Bugs fixed by updating specs, not manual edits

## Phase Status

✅ Phase I — Completed  
⏳ Phase II — File persistence (future)  
⏳ Phase III — API layer (future)

## Author

Arif Hussain

⏱️ Time: 10 minutes
