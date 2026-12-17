"""Scheduler: assigns events to rooms by capacity and equipment.

Each room is used once so no two events collide. Time-based booking,
where a room can hold multiple non-overlapping events.
"""

from src.exceptions import NoSuitableRoomError


class Scheduler:
    """Assigns events to rooms based on capacity and equipment."""

    def __init__(self, rooms, events):
        self._rooms = list(rooms)
        self._events = list(events)
        self._assignments = {}   # event name - room
        self._unassigned = []    # list of event - reason

    def run(self):
        """Attempt to assign every event to a suitable, available room."""
        taken_room_ids = set()
        for event in self._events:
            try:
                room = self._find_room(event, taken_room_ids)
                self._assignments[event.name] = room
                taken_room_ids.add(room.id)
            except NoSuitableRoomError as err:
                self._unassigned.append((event, str(err)))
                print(f"  Could not assign {event.name}: {err}")

    def _find_room(self, event, taken_ids):
        """Return the first room that fits the event and isn't already taken."""
        for room in self._rooms:
            if room.id in taken_ids:
                continue
            if room.can_fit(event.attendees) and room.has_equipment(event.required_equipment):
                return room
        raise NoSuitableRoomError(
            f"No available room fits {event.name} "
            f"(needs {event.attendees} seats, equipment {event.required_equipment})"
        )

    @property
    def assignments(self):
        return dict(self._assignments)

    @property
    def unassigned(self):
        return list(self._unassigned)

    def print_schedule(self):
        """Print the final assignments and anything left unassigned."""
        print("\n--- Final Schedule ---")
        if not self._assignments:
            print("  (no assignments made)")
        for event_name, room in self._assignments.items():
            print(f"  {event_name:20s} -> {room.id} (cap {room.capacity})")
        if self._unassigned:
            print(f"\n  Unassigned events: {len(self._unassigned)}")
            for event, reason in self._unassigned:
                print(f"    - {event.name}: {reason}")