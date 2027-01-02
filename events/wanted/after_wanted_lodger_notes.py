# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wanted_lodger_notes [wanted/lodger_notes.py]: have_it_out_with_the_goose on a win (in 2 to 8 days)
# --- End of story links ---

# Follows wanted_lodger_notes, when "have_it_out_with_the_goose" went well.

EVENT = {
    "id": "after_wanted_lodger_notes",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "wanted_lodger_notes",
        "option": "have_it_out_with_the_goose",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "conditions": {"flags": ["goose_lodger", "wanted_geese"]},
    "title": "No Report This Week",
    "description": "Since **you argued with your goose lodger**, the flock hasn't had a single report. They've noticed. A goose with a bag is at the door to ask what's happened to their spy.",
    "options": [
        {
            "label": "Say there's nothing to report",
            "description": "You lead a very boring life.",
            "critical_success": "You're so boring that they close your file for good and apologise for the trouble.",
            "success": "The goose yawns, nods and leaves.",
            "mild_success": "It writes 'dull' and looks unconvinced.",
            "mild_failure": "It asks to see for itself.",
            "failure": "It finds your bread bin and takes a full statement from the loaf.",
            "critical_failure": "It moves into the porch to do the reporting in person.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "shifty",
            "standing": {"failure": {"geese": "-1"}, "critical_failure": {"geese": "-1"}},
        },
        {
            "label": "Feed it the wrong information",
            "description": "'Sleeps on the right. Hates bread.'",
            "critical_success": "The flock is so confused that they pay you to explain, then get confused all over again.",
            "success": "It trots off with a bag full of nonsense.",
            "mild_success": "It takes it down, slowly, watching you.",
            "mild_failure": "It tests the bread claim. You fail.",
            "failure": "It knows you sleep on the left. It honks this loudly.",
            "critical_failure": "Forty geese arrive to check, and every one of them sits on your bed.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+S"},
            "standing": {"failure": {"geese": "-1"}, "critical_failure": {"geese": "-2"}},
        },
        {
            "label": "Offer a peace loaf",
            "description": "A good bakery one.",
            "critical_success": "The goose with the bag is very touched and leaves you a very special feather.",
            "success": "Bread accepted. The argument is over.",
            "mild_success": "It takes the loaf, but hasn't made up its mind yet.",
            "mild_failure": "It calls it a bribe, and eats it.",
            "failure": "It's the wrong kind of loaf.",
            "critical_failure": "It was sliced. You have insulted the whole flock.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "money_lost": {
                "critical_success": "-XS",
                "success": "-XS",
                "mild_success": "-XS",
                "mild_failure": "-XS",
                "failure": "-XS",
                "critical_failure": "-XS",
            },
            "standing": {
                "critical_success": {"geese": "+2"},
                "success": {"geese": "+1"},
                "critical_failure": {"geese": "-2"},
            },
        },
    ],
}
