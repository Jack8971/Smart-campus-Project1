"""Smart Campus Event Scheduler - entry point.

Loads data from JSON, runs the scheduler, and prints the assignments.
"""

from src.data_loader import DataLoader
from src.scheduler import Scheduler


def main():
    print("Smart Campus Event Scheduler")
    print("-" * 40)

    loader = DataLoader("data/campus_data.json")
    rooms, events = loader.load()

    print(f"\nLoaded {len(rooms)} rooms and {len(events)} events.")
    if loader.errors:
        print(f"Skipped {len(loader.errors)} invalid records during load.")

    scheduler = Scheduler(rooms, events)
    scheduler.run()
    scheduler.print_schedule()


if __name__ == "__main__":
    main()