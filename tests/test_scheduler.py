"""Tests for the Smart Campus Event Scheduler.

Run from the project root with:  python -m unittest discover tests
"""

import unittest
from src.room import Room
from src.event import Event
from src.booking import Booking
from src.scheduler import Scheduler
from src.data_loader import DataLoader
from src.exceptions import (
    InvalidRoomError,
    InvalidEventError,
    TimeConflictError,
)


class TestRoom(unittest.TestCase):
    def test_valid_room(self):
        r = Room("R1", 10, ["projector"])
        self.assertEqual(r.id, "R1")
        self.assertEqual(r.capacity, 10)
        self.assertEqual(r.equipment, ["projector"])

    def test_can_fit(self):
        r = Room("R1", 10, [])
        self.assertTrue(r.can_fit(5))
        self.assertTrue(r.can_fit(10))
        self.assertFalse(r.can_fit(11))

    def test_has_equipment(self):
        r = Room("R1", 10, ["projector", "whiteboard"])
        self.assertTrue(r.has_equipment(["projector"]))
        self.assertTrue(r.has_equipment(["projector", "whiteboard"]))
        self.assertFalse(r.has_equipment(["microphone"]))

    def test_invalid_capacity(self):
        with self.assertRaises(InvalidRoomError):
            Room("R1", 0, [])
        with self.assertRaises(InvalidRoomError):
            Room("R1", -3, [])

    def test_invalid_id(self):
        with self.assertRaises(InvalidRoomError):
            Room("", 10, [])


class TestEvent(unittest.TestCase):
    def test_valid_event(self):
        e = Event("Coding Club", 30, ["projector"])
        self.assertEqual(e.name, "Coding Club")
        self.assertEqual(e.attendees, 30)

    def test_invalid_attendees(self):
        with self.assertRaises(InvalidEventError):
            Event("Bad", -5, [])
        with self.assertRaises(InvalidEventError):
            Event("Bad", 0, [])

    def test_invalid_equipment(self):
        with self.assertRaises(InvalidEventError):
            Event("Bad", 10, "not a list")


class TestBooking(unittest.TestCase):
    def setUp(self):
        self.room = Room("R1", 20, ["projector"])
        self.event = Event("E", 10, ["projector"], "09:00", "10:00")

    def test_valid_booking(self):
        b = Booking(self.event, self.room, "09:00", "10:00")
        self.assertEqual(b.room.id, "R1")

    def test_invalid_time_range(self):
        with self.assertRaises(TimeConflictError):
            Booking(self.event, self.room, "10:00", "09:00")

    def test_overlap_same_room(self):
        b1 = Booking(self.event, self.room, "09:00", "10:00")
        b2 = Booking(self.event, self.room, "09:30", "10:30")
        self.assertTrue(b1.overlaps(b2))

    def test_no_overlap_same_room(self):
        b1 = Booking(self.event, self.room, "09:00", "10:00")
        b2 = Booking(self.event, self.room, "10:00", "11:00")
        self.assertFalse(b1.overlaps(b2))

    def test_no_overlap_different_rooms(self):
        other = Room("R2", 10, ["projector"])
        b1 = Booking(self.event, self.room, "09:00", "10:00")
        b2 = Booking(self.event, other, "09:00", "10:00")
        self.assertFalse(b1.overlaps(b2))


class TestScheduler(unittest.TestCase):
    def test_assigns_valid_events(self):
        rooms = [Room("R1", 40, ["projector"])]
        events = [Event("E", 20, ["projector"], "09:00", "10:00")]
        s = Scheduler(rooms, events)
        s.run()
        self.assertEqual(len(s.bookings), 1)
        self.assertEqual(len(s.unassigned), 0)

    def test_unassignable_event(self):
        rooms = [Room("R1", 5, [])]
        events = [Event("Too big", 100, [], "09:00", "10:00")]
        s = Scheduler(rooms, events)
        s.run()
        self.assertEqual(len(s.bookings), 0)
        self.assertEqual(len(s.unassigned), 1)


class TestDataLoader(unittest.TestCase):
    def test_load_valid_file(self):
        loader = DataLoader("data/campus_data.json")
        rooms, events = loader.load()
        self.assertEqual(len(rooms), 2)
        self.assertEqual(len(events), 2)
        self.assertEqual(len(loader.errors), 0)

    def test_load_invalid_file_keeps_running(self):
        loader = DataLoader("data/campus_data_invalid.json")
        rooms, events = loader.load()
        self.assertEqual(len(rooms), 1)
        self.assertEqual(len(events), 2)
        self.assertEqual(len(loader.errors), 2)


if __name__ == "__main__":
    unittest.main()