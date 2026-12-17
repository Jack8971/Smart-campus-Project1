"""Smart Campus Event Scheduler - entry point.

Loads data, runs the scheduler, prints the
bookings, and demonstrates time-conflict detection.
"""

from src.data_loader import DataLoader
from src.scheduler import Scheduler
from src.event import Event
from src.booking import Booking


def main():
    print("Smart Campus Event Scheduler")
    print("-" * 40)

    # Both Data files below
    loader = DataLoader("data/campus_data_invalid.json")
    # loader = DataLoader("data/campus_data.json")
    rooms, events = loader.load()

    print(f"\nLoaded {len(rooms)} rooms and {len(events)} events, validated in parallel.")

    scheduler = Scheduler(rooms, events)
    scheduler.run()
    scheduler.print_schedule()

    # The Booking time conflict detection.
    print("\n Time-conflict detection demo")
    if scheduler.bookings:
        existing = scheduler.bookings[0]
        probe_event = Event("Probe Event", 10, existing.room.equipment[:1], "10:00", "11:00")
        probe_booking = Booking(probe_event, existing.room, "10:00", "11:00")
        if probe_booking.overlaps(existing):
            print(
                f"  Conflict detected: Probe Event ({probe_booking.start}-{probe_booking.end}) "
                f"overlaps {existing.event.name} ({existing.start}-{existing.end}) in {existing.room.id}"
            )
        else:
            print("  No overlap detected.")


if __name__ == "__main__":
    main()