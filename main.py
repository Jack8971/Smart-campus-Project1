"""Smart Campus Event Scheduler - entry point.

Demonstrates Room and Event construction and shows the custom
exceptions firing on invalid data.
"""

from src.room import Room
from src.event import Event
from src.exceptions import InvalidEventError, InvalidRoomError


def main():
    print("Smart Campus Event Scheduler")
    print("-" * 40)

    # Build a valid room and a valid event, then check the room fits.
    room = Room("R101", capacity=40, equipment=["projector", "whiteboard"])
    event = Event("Coding Club", attendees=30, required_equipment=["projector"])

    print("Created:", room)
    print("Created:", event)
    print(f"Can {room.id} fit {event.name}? {room.can_fit(event.attendees)}")
    print(f"Does {room.id} have the required equipment? {room.has_equipment(event.required_equipment)}")

    # Show that invalid input raises custom exceptions.
    print()
    print("Attempting to create an invalid event (attendees = -5):")
    try:
        Event("Bad Event", attendees=-5, required_equipment=["whiteboard"])
    except InvalidEventError as err:
        print(f"  Caught InvalidEventError: {err}")

    print("Attempting to create an invalid room (capacity = 0):")
    try:
        Room("R999", capacity=0, equipment=[])
    except InvalidRoomError as err:
        print(f"  Caught InvalidRoomError: {err}")


if __name__ == "__main__":
    main()