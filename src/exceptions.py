"""Custom exceptions for the Smart Campus Event Scheduler.

Having our own exception types makes error handling cleaner than
catching generic ValueError everywhere.
"""


class SchedulerError(Exception):
    """Base class for all scheduler-specific exceptions."""
    pass


class InvalidEventError(SchedulerError):
    """Raised when an event record fails validation (bad attendees, missing name, etc.)."""
    pass


class InvalidRoomError(SchedulerError):
    """Raised when a room record fails validation (bad capacity, missing id, etc.)."""
    pass


class NoSuitableRoomError(SchedulerError):
    """Raised when no room can host a given event."""
    pass


class TimeConflictError(SchedulerError):
    """Raised when a booking overlaps another or has an invalid time range."""
    pass