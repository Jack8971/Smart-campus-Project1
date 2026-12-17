"""Booking class: a scheduled event in a room during a time slot.

Includes time-conflict detection so a room isn't booked for two
overlapping events.
"""

from datetime import time
from src.exceptions import TimeConflictError


def _parse_time(value):
    """Convert 'HH:MM' into a datetime.time, or pass a time through untouched."""
    if isinstance(value, time):
        return value
    hours, minutes = value.split(":")
    return time(int(hours), int(minutes))


class Booking:
    """An event placed in a specific room over a specific time window."""

    def __init__(self, event, room, start_time, end_time):
        start = _parse_time(start_time)
        end = _parse_time(end_time)
        if end <= start:
            raise TimeConflictError(
                f"Booking for {event.name}: end time ({end}) must be after start time ({start})"
            )
        self._event = event
        self._room = room
        self._start = start
        self._end = end

    @property
    def event(self):
        return self._event

    @property
    def room(self):
        return self._room

    @property
    def start(self):
        return self._start

    @property
    def end(self):
        return self._end

    def overlaps(self, other):
        """True if this booking shares a room and overlaps in time with another."""
        if self._room.id != other.room.id:
            return False
        return self._start < other.end and other.start < self._end

    def __repr__(self):
        return f"Booking({self._event.name} in {self._room.id}, {self._start}-{self._end})"