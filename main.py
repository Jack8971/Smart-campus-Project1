"""Smart Campus Event Scheduler - entry point.

Loads rooms and events from JSON via the DataLoader and prints them.
"""

from src.data_loader import DataLoader


def main():
    print("Smart Campus Event Scheduler")
    print("-" * 40)

    loader = DataLoader("data/campus_data.json")
    rooms, events = loader.load()

    print(f"\nLoaded {len(rooms)} rooms:")
    for room in rooms:
        print(f"  {room}")

    print(f"\nLoaded {len(events)} events:")
    for event in events:
        print(f"  {event}")

    if loader.errors:
        print(f"\nTotal invalid records skipped: {len(loader.errors)}")
    else:
        print("\nAll records loaded successfully.")


if __name__ == "__main__":
    main()