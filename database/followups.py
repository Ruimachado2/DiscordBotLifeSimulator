"""
Follow-up events waiting for their day.
"""

from .connection import connect


def schedule_event(event_id, day):
    with connect() as db:
        db.execute(
            "INSERT INTO scheduled (event_id, day) VALUES (?, ?)",
            (event_id, day)
        )


def get_scheduled():
    """Every waiting follow-up as (event_id, day), soonest first."""

    with connect() as db:
        return db.execute(
            "SELECT event_id, day FROM scheduled ORDER BY day, rowid"
        ).fetchall()


def unschedule(event_id, up_to_day):
    """Remove an event's follow-ups that were due by up_to_day."""

    with connect() as db:
        db.execute(
            "DELETE FROM scheduled WHERE event_id = ? AND day <= ?",
            (event_id, up_to_day)
        )


def drop_expired(before_day):
    """Forget follow-ups that were due before before_day."""

    with connect() as db:
        db.execute("DELETE FROM scheduled WHERE day < ?", (before_day,))
