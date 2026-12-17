# Project1-Hackathon
# Smart Campus Event Scheduler

**Advanced Programming - Final Exam Hackathon (Individual)**
**Project 1**: Smart Campus Event Scheduler
**Stretch goal implemented**: Booking class with time slots and time-conflict detection

**Author:** Jackson

## Project Description

A system that assigns campus rooms to student events while respecting
capacity and equipment constraints. It loads event and room data from JSON,
validates every record in parallel, and assigns each event to a suitable
room without double-booking.

### Core Scope Implemented

- `Room`, `Event`, and `Scheduler` classes with clear responsibilities
- JSON loading with validation of event requests and room data
  (attendees > 0, known equipment, non-empty ids)
- Event assignment that respects both room capacity and required equipment
- Parallel validation of room and event records
- Custom exceptions for invalid events and events with no suitable room
- Program keeps running after invalid records

### Stretch Goal Implemented

- `Booking` class that stores an event, a room, and a time window
- Time-conflict detection so a single room can host multiple
  non-overlapping events

## Programming Language

**Python** was chosen for the following reasons:

1. **First-class OOP** - classes, encapsulation via naming conventions
   and `@property`, inheritance for the exception hierarchy
2. **Built-in parallelism** - `concurrent.futures.ThreadPoolExecutor`
   is in the standard library, no external install required
3. **Native JSON support** - the `json` module handles the starter
   data format directly
4. **`datetime` module** - makes time-slot parsing and comparisons
   trivial for the Booking stretch goal
5. **Zero external dependencies** - the grader does not need to
   install anything beyond Python itself

## System Design

```
campus-event-scheduler/
├── main.py                           Entry point
├── data/
│   ├── campus_data.json              Starter data (extended with time slots)
│   └── campus_data_invalid.json      Test file with bad records
├── src/
│   ├── __init__.py
│   ├── exceptions.py                 SchedulerError + 4 custom subclasses
│   ├── room.py                       Room class
│   ├── event.py                      Event class
│   ├── booking.py                    Booking class (stretch goal)
│   ├── data_loader.py                Parallel JSON loader
│   └── scheduler.py                  Scheduler engine
└── tests/
    ├── __init__.py
    └── test_scheduler.py             17 unit tests
```

| Class | Responsibility |
|---|---|
| `Room` | A campus room with a capacity and equipment list; validates its own data on construction. |
| `Event` | A student event with attendee count, equipment needs, and optional time window. |
| `Booking` | Pairs an event with a room over a time slot; detects overlaps with other bookings. |
| `Scheduler` | Walks the event list and assigns each one to a room as a `Booking`. |
| `DataLoader` | Reads the JSON file and validates records in parallel. |

Encapsulation is enforced throughout: attributes are stored privately
(`_name`) and exposed through read-only `@property` getters. Lists are
defensively copied so outside code cannot mutate internal state.

## Parallel Component

The `DataLoader` uses a `ThreadPoolExecutor` with four workers to
validate room and event records in parallel. Each worker calls either
`_build_room` or `_build_event`, which returns a `(object, error)` tuple.
Because workers never touch shared mutable state, they each return
their own result, no locks or thread-safe collections are required.
The main thread collects the results after the pool finishes.

## Exception Handling Strategy

Four custom exceptions, all inheriting from `SchedulerError`:

| Exception | When | Recovery |
|---|---|---|
| `InvalidEventError` | Bad event data (negative attendees, missing name, equipment not a list of strings) | `DataLoader` logs and skips the record |
| `InvalidRoomError` | Bad room data (negative capacity, missing id, equipment not a list of strings) | `DataLoader` logs and skips the record |
| `NoSuitableRoomError` | No room satisfies an event's capacity and equipment needs | `Scheduler` marks the event unassigned and continues |
| `TimeConflictError` | Booking end time is not after its start time | Booking construction fails; `Scheduler` tries the next room |

Each exception message includes the offending value for easier debugging.
`Scheduler.run` catches `NoSuitableRoomError` per event so one
unassignable event does not stop the remaining events from being placed.

## How to Run

```bash
python main.py
```

### Running the Tests

```bash
python -m unittest discover tests
```

### Example Output (valid data)

```
Smart Campus Event Scheduler
----------------------------------------

Loaded 2 rooms and 2 events, validated in parallel.

 Final Schedule
  Coding Club          -> R101  09:00:00-10:30:00
  Math Society         -> R202  09:30:00-11:00:00

 Time-conflict detection demo
  Conflict detected: Probe Event (10:00:00-11:00:00) overlaps Coding Club (09:00:00-10:30:00) in R101
```

### Example Output (invalid data — change `data/campus_data.json` to `data/campus_data_invalid.json` in `main.py`)

```
Smart Campus Event Scheduler
----------------------------------------
  Skipped: [ROOM] Room R999: capacity must be positive, got -5
  Skipped: [EVENT] Event Bad Attendees: attendees must be positive, got -3

Loaded 1 rooms and 2 events, validated in parallel.
  Could not assign Impossible Event: No available room fits Impossible Event at 12:00-13:00 (needs 500 seats, equipment ['projector'])

 Final Schedule
  Valid Event          -> R101  09:00:00-10:00:00

  Unassigned events: 1
    - Impossible Event: No available room fits Impossible Event at 12:00-13:00 (needs 500 seats, equipment ['projector'])

 Time-conflict detection demo
  No overlap detected.
```

## Data Format

```json
{
    "rooms": [
    {"id": "R101", "capacity": 40, "equipment": ["projector", "whiteboard"]},
    {"id": "R202", "capacity": 25, "equipment": ["whiteboard"]}
    ],
    "events": [
    {"name": "Coding Club", "attendees": 30, "requiredEquipment": ["projector"], "startTime": "09:00", "endTime": "10:30"},
    {"name": "Math Society", "attendees": 20, "requiredEquipment": ["whiteboard"], "startTime": "09:30", "endTime": "11:00"}
    ]
}
```

Time fields use 24-hour `HH:MM` format. The original starter data from
the brief did not include times; these were added so the Booking stretch
goal has something to check.

## Known Limitations

- Assignment algorithm is first-fit, not optimal. Reordering the input
  could leave an event unassigned where a smarter algorithm would
  have found a placement. The second stretch goal ("Choose the
  smallest suitable room") was not implemented.
- Time values are parsed only as `HH:MM` on a single day. Events that
  span midnight or multiple days are not supported.
- All data is loaded in one pass from a single JSON file, no incremental
  updates or persistent layer.
- Parallel validation uses threads, which is appropriate here because
  the validation work is small and I/O-bound. For CPU-bound workloads
  a `ProcessPoolExecutor` would be a better choice to use.