"""Data loader: reads campus data from JSON and builds Room/Event objects.

Records are validated in parallel with a ThreadPoolExecutor, each
worker returns its own result so no shared state is touched.
"""

import json
from concurrent.futures import ThreadPoolExecutor
from src.room import Room
from src.event import Event
from src.exceptions import InvalidRoomError, InvalidEventError


class DataLoader:
    """Loads rooms and events from a JSON file with parallel validation."""

    def __init__(self, file_path):
        self._file_path = file_path
        self._rooms = []
        self._events = []
        self._errors = []

    def load(self):
        """Read the JSON file and build validated Room and Event lists."""
        with open(self._file_path, "r") as f:
            data = json.load(f)

        self._rooms = self._parallel_build(data.get("rooms", []), self._build_room)
        self._events = self._parallel_build(data.get("events", []), self._build_event)
        return self._rooms, self._events

    def _parallel_build(self, records, builder):
        """Run builder on every record in parallel; returns list of valid objects."""
        valid = []
        with ThreadPoolExecutor(max_workers=4) as executor:
            for obj, error in executor.map(builder, records):
                if obj is not None:
                    valid.append(obj)
                elif error:
                    self._errors.append(error)
                    print(f"  Skipped: {error}")
        return valid

    def _build_room(self, record):
        try:
            room = Room(
                record.get("id"),
                record.get("capacity"),
                record.get("equipment", []),
            )
            return room, None
        except InvalidRoomError as err:
            return None, f"[ROOM] {err}"

    def _build_event(self, record):
        try:
            event = Event(
                record.get("name"),
                record.get("attendees"),
                record.get("requiredEquipment", []),
                record.get("startTime"),
                record.get("endTime"),
            )
            return event, None
        except InvalidEventError as err:
            return None, f"[EVENT] {err}"

    @property
    def rooms(self):
        return list(self._rooms)

    @property
    def events(self):
        return list(self._events)

    @property
    def errors(self):
        return list(self._errors)