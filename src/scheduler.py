"""Scheduler: assigns events to rooms by capacity and equipment.

Now uses Booking objects, so the same room can host multiple events
as long as their time slots do not overlap.
"""

from src.booking import Booking
from src.exceptions import NoSuitableRoomError


class Scheduler:
    """Assigns events to rooms as Bookings with time-conflict checks."""

    def __init__(self, rooms, events):
        self._rooms = list(rooms)
        self._events = list(events)
        self._bookings = []
        self._unassigned = []

    def run(self):
        """Attempt to assign every event to a suitable room."""
        for event in self._events:
            try:
                booking = self._book(event)
                self._bookings.append(booking)
            except NoSuitableRoomError as err:
                self._unassigned.append((event, str(err)))
                print(f"  Could not assign {event.name}: {err}")

    def _book(self, event):
        """Find a room that fits the event and has no conflicting booking."""
        for room in self._rooms:
            if not room.can_fit(event.attendees):
                continue
            if not room.has_equipment(event.required_equipment):
                continue
            candidate = Booking(event, room, event.start_time, event.end_time)
            if not any(candidate.overlaps(b) for b in self._bookings):
                return candidate
        raise NoSuitableRoomError(
            f"No available room fits {event.name} "
            f"at {event.start_time}-{event.end_time} "
            f"(needs {event.attendees} seats, equipment {event.required_equipment})"
        )

    @property
    def bookings(self):
        return list(self._bookings)

    @property
    def unassigned(self):
        return list(self._unassigned)

    def print_schedule(self):
        """Print the final bookings and anything left unassigned."""
        print("\n Final Schedule")
        if not self._bookings:
            print("  (no bookings made)")
        for b in self._bookings:
            print(f"  {b.event.name:20s} -> {b.room.id}  {b.start}-{b.end}")
        if self._unassigned:
            print(f"\n  Unassigned events: {len(self._unassigned)}")
            for event, reason in self._unassigned:
                print(f"    - {event.name}: {reason}")