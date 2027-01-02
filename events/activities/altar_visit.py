# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   altar_offering [altar/altar_offering.py]: go_and_find_grizelda_s_altar (next day)
# --- End of story links ---

# Visiting Grizelda's altar (an activity: players pick it with /activity).
# It leads to the altar the next day (events/altar/altar_offering.py).

EVENT = {
    "id": "activity_altar_visit",
    # An activity: never the day's event, its options are picked with /activity.
    "activity": True,
    "title": "A Walk in the Woods",
    "description": "Past the sign that says 'NO', there's supposed to be an old altar. Somebody's left fresh flowers on the path.",
    "options": [
        {
            "label": "Go and find Grizelda's altar",
            "description": "Follow the flowers. Tomorrow you'll be standing in front of her.",
            "critical_success": "The path almost leads you there by the hand, past a deer that bows. Tomorrow, the altar.",
            "success": "A lovely walk, and at the end of it, a clearing you'll come back to tomorrow.",
            "mild_success": "You get a bit lost, but you find the way. You'll be back tomorrow.",
            "mild_failure": "You walk in circles for an hour, then spot the clearing just as it gets dark. Tomorrow, then.",
            "failure": "Nettles. So many nettles. But you know where the altar is now, and you'll go tomorrow.",
            "critical_failure": "You fall in a ditch, lose a shoe, and find the clearing by falling into it. You'll go back tomorrow with both shoes.",
            "checks": {"fitness": 1},
            "effects": {"stress": "-S", "fitness": "+XS"},
            "failure_effects": {"happiness": "-S"},
            "followup": {"event": "altar_offering", "in_days": 1},
            "failure_followup": {"event": "altar_offering", "in_days": 1},
        },
        {
            "label": "Leave flowers on the path for Grizelda",
            "description": "Don't go all the way. Just leave something nice.",
            "critical_success": "The flowers vanish while you're still looking at them. Far away, someone stone-faced smiles. Grizelda likes you.",
            "success": "You leave a posy at the edge of the woods. The breeze turns warm for a moment. Grizelda noticed.",
            "mild_success": "You leave the flowers. A squirrel eats one. The rest, she takes.",
            "mild_failure": "You leave the flowers. You think a goat ate them.",
            "failure": "You trip and squash the flowers on the way. She doesn't want squashed flowers.",
            "critical_failure": "You leave the flowers on the wrong path, at the wrong altar, for the wrong god. How embarrassing.",
            "checks": {"happiness": 1},
            "effects": {"money": "-XS", "happiness": "+S"},
            "failure_effects": {"stress": "+XS"},
            "sets": {"rep": {"goddess": "+1"}},
        },
    ],
}
