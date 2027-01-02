# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   park_bandstand_solo [the_park/bandstand_solo.py]: sing on a win (in 3 days)
# --- End of story links ---

# The Bandstand Wants You Back

EVENT = {
    "id": "park_bandstand_booking",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Bandstand Wants You Back",
    "after": {"event": "park_bandstand_solo", "option": "sing", "outcome": "win", "in_days": 3},
    "description": "Word of your singing has got round. A hand-lettered poster on the bandstand announces your return, 'by overwhelming demand', this afternoon. Nobody asked you.",
    "options": [
        {
            "label": "Give them the hits",
            "description": "All one of them.",
            "critical_success": "They know the words. They sing them back. You're carried round the duck pond on a deckchair and showered with coins.",
            "success": "A solid set, and the collection tin does nicely.",
            "mild_success": "They enjoy it, though one woman says it was better the first time.",
            "mild_failure": "Your one song, four times. The crowd thins.",
            "failure": "It rains, the poster runs, and you finish to a single dog.",
            "critical_failure": "The crowd demands their money back. It was free, but they're so fierce that you hand some over.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "money_gained": {"critical_success": "+M", "success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Try new material",
            "description": "Artists grow.",
            "critical_success": "Your new song about the park bins is instantly a local anthem. The council wants it for the answering machine.",
            "success": "The new song lands. People leave humming it.",
            "mild_success": "They tolerate the new one while waiting for the old one.",
            "mild_failure": "The new song has a middle part that nobody can sing, including you.",
            "failure": "Someone shouts for the old stuff until you give in.",
            "critical_failure": "The new song summons every dog in the park, at once, onto the stage.",
            "difficulty": "hard",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+L", "intelligence": "+S"},
            "sets": {"rep": {"council": "+1"}},
        },
        {
            "label": "Cancel because of a disagreement",
            "key": "cancel_due_to_artistic_differences",
            "description": "With yourself.",
            "critical_success": "Your absence causes a sensation. Your legend doubles and you have a nap.",
            "success": "You leave a gracious note and enjoy a quiet afternoon.",
            "mild_success": "You slip away, though someone spots you behind the ice cream van.",
            "mild_failure": "They send a group of pensioners to your door.",
            "failure": "Someone adds a rude word to the poster.",
            "critical_failure": "The audience waits all night and blames you for their colds.",
            "difficulty": "easy",
            "effects": {"stress": "-M"},
        },
    ],
}
