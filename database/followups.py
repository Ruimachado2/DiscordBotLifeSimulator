"""
Follow-up events waiting for their day.
"""

from .connection import connect, current_game, remembered


def schedule_event(event_id, day):
    with connect() as db:
        db.execute(
            "INSERT INTO scheduled (game_id, event_id, day) VALUES (?, ?, ?)",
            (current_game(), event_id, day),
        )


@remembered(list)
def get_scheduled():
    """Every waiting follow-up as (event_id, day), soonest first."""

    with connect() as db:
        return db.execute(
            "SELECT event_id, day FROM scheduled WHERE game_id = ? ORDER BY day, rowid",
            (current_game(),),
        ).fetchall()


def unschedule(event_id, up_to_day):
    """Remove an event's follow-ups that were due by up_to_day."""

    with connect() as db:
        db.execute(
            "DELETE FROM scheduled WHERE game_id = ? AND event_id = ? AND day <= ?",
            (current_game(), event_id, up_to_day),
        )


def postpone_scheduled(event_ids, days=1):
    """Put these events' follow-ups back by some days (time standing still)."""

    with connect() as db:
        db.executemany(
            "UPDATE scheduled SET day = day + ? WHERE game_id = ? AND event_id = ?",
            [(days, current_game(), event_id) for event_id in event_ids],
        )


def drop_expired_followup_events(before_day):
    """Forget follow-ups that were due before before_day."""

    with connect() as db:
        db.execute(
            "DELETE FROM scheduled WHERE game_id = ? AND day < ?", (current_game(), before_day)
        )
