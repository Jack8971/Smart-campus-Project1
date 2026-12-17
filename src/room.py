"""Room class: a campus room with capacity and equipment.

Attributes are stored privately and exposed through read-only
properties so they can't be changed after the Room is created.
"""

from src.exceptions import InvalidRoomError


class Room:
    """A physical room on campus that can host events."""

    def __init__(self, room_id, capacity, equipment):
        # Validate everything up front so a Room, once built, is always valid.
        if not isinstance(room_id, str) or not room_id.strip():
            raise InvalidRoomError("Room id must be a non-empty string")
        if not isinstance(capacity, int) or capacity <= 0:
            raise InvalidRoomError(f"Room {room_id}: capacity must be positive, got {capacity}")
        if not isinstance(equipment, list) or not all(isinstance(e, str) for e in equipment):
            raise InvalidRoomError(f"Room {room_id}: equipment must be a list of strings")

        self._id = room_id
        self._capacity = capacity
        self._equipment = list(equipment)  # copy so outside code can't mutate it

    @property
    def id(self):
        return self._id

    @property
    def capacity(self):
        return self._capacity

    @property
    def equipment(self):
        return list(self._equipment)

    def can_fit(self, attendees):
        """Return True if the room is large enough for this many attendees."""
        return attendees <= self._capacity

    def has_equipment(self, required):
        """Return True if the room has every piece of required equipment."""
        return all(item in self._equipment for item in required)

    def __repr__(self):
        return f"Room({self._id}, cap={self._capacity}, equip={self._equipment})"