# Project1-Hackathon
# Smart Campus Event Scheduler

**Advanced Programming — Final Exam Hackathon (Individual)**
**Project 1**: Smart Campus Event Scheduler
**Stretch goal implemented**: Booking class with time slots and time-conflict detection

## Project Description

A system that assigns campus rooms to student events while respecting
capacity and equipment constraints. It loads event and room data from JSON,
validates every record in parallel, and assigns each event to a suitable
room without double-booking.

## Status

This is the projects 4th commit

## How to Run

```
Python main.py
```

## Programming Language

Python — justification and full documentation

## Project Structure

```
campus-event-scheduler/
├── .gitignore
├── README.md
├── main.py
├── data/
│   └── campus_data.json
├── src/
│   ├── __init__.py
│   ├── data_loader.py
│   ├── exceptions.py
│   ├── room.py
│   └── event.py
│   └── scheduler.py
└── tests/
    └── .gitkeep
```