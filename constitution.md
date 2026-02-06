# Todo CLI — Constitution

## Purpose
This project demonstrates Spec-Driven Development by building a minimal command-line Todo application using Python. The goal is not feature richness, but correctness, clarity, and adherence to specification-first engineering.

## Core Principles
- Specification before implementation
- No manual coding outside spec refinement
- Simplicity over completeness
- Deterministic, predictable behavior
- Clear separation of concerns

## Scope (Phase I)
- Single-user command-line application
- In-memory task storage only
- CRUD operations on tasks
- Task completion tracking

## Non-Goals
- No database or file persistence
- No web or GUI interface
- No authentication
- No concurrency or multi-user support
- No external frameworks

## Technology
- Python 3
- Standard Library only

## Development Process
All code must be generated via Claude Code using written specifications. If behavior is incorrect, the specification must be updated instead of manually modifying the code.

## Success Criteria
- All Phase I requirements implemented
- Code runs without errors
- Behavior matches specification exactly
