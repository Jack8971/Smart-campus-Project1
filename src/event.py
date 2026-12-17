"""Event class: a student event that needs a room assigned.

Validation runs at construction so any Event instance is trustworthy.
Time fields are optional until the Booking class uses them.
"""

from src.exceptions import InvalidEventError


class Event:
    """A student event with an attendee count, equipment needs, and a time window."""

    def __init__(self, name, attendees, required_equipment, start_time=None, end_time=None):
        if not isinstance(name, str) or not name.strip():
            raise InvalidEventError("Event name must be a non-empty string")
        if not isinstance(attendees, int) or attendees <= 0:
            raise InvalidEventError(f"Event {name}: attendees must be positive, got {attendees}")
        if not isinstance(required_equipment, list) or not all(isinstance(e, str) for e in required_equipment):
            raise InvalidEventError(f"Event {name}: requiredEquipment must be a list of strings")

        self._name = name
        self._attendees = attendees
        self._required_equipment = list(required_equipment)
        self._start_time = start_time
        self._end_time = end_time

    # Read-only accessors for the event's attributes

    @property
    def name(self):
        return self._name

    @property
    def attendees(self):
        return self._attendees

    @property
    def required_equipment(self):
        return list(self._required_equipment)

    @property
    def start_time(self):
        return self._start_time

    @property
    def end_time(self):
        return self._end_time

    def __repr__(self):
        time_part = f" {self._start_time}-{self._end_time}" if self._start_time else ""
        return f"Event({self._name}, {self._attendees} ppl, needs {self._required_equipment}{time_part})"