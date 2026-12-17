"""Data loader: reads campus data from JSON and builds Room/Event objects.

Invalid records are caught and logged so the program keeps running
after bad data.
"""

import json
from src.room import Room
from src.event import Event
from src.exceptions import InvalidRoomError, InvalidEventError


class DataLoader:
    """Loads rooms and events from a JSON file, skipping invalid records."""

    def __init__(self, file_path):
        self._file_path = file_path
        self._rooms = []
        self._events = []
        self._errors = []

    def load(self):
        """Read the JSON file and build validated Room and Event lists"""
        with open(self._file_path, "r") as f:
            data = json.load(f)

        self._rooms = self._load_rooms(data.get("rooms", []))
        self._events = self._load_events(data.get("events", []))
        return self._rooms, self._events

    def _load_rooms(self, raw_rooms):
        valid = []
        for record in raw_rooms:
            try:
                room = Room(
                    record.get("id"),
                    record.get("capacity"),
                    record.get("equipment", []),
                )
                valid.append(room)
            except InvalidRoomError as err:
                self._errors.append(f"[ROOM] {err}")
                print(f"  Skipped invalid room: {err}")
        return valid

    def _load_events(self, raw_events):
        valid = []
        for record in raw_events:
            try:
                event = Event(
                    record.get("name"),
                    record.get("attendees"),
                    record.get("requiredEquipment", []),
                )
                valid.append(event)
            except InvalidEventError as err:
                self._errors.append(f"[EVENT] {err}")
                print(f"  Skipped invalid event: {err}")
        return valid

    @property
    def rooms(self):
        return list(self._rooms)

    @property
    def events(self):
        return list(self._events)

    @property
    def errors(self):
        return list(self._errors)