# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_neighbour_watching [cast/neighbour_watching.py]: any option except close_your_curtains_for_ever on a win (in 5 to 14 days)
# May book:
#   cast_neighbour_deputy [cast/neighbour_deputy.py]: keep_a_faithful_log on a win (in 6 to 14 days), if its conditions hold
# --- End of story links ---

# Having made friends, the neighbour shares the telescope.

EVENT = {
    "id": "cast_neighbour_telescope",
    "faction": "neighbours",
    "conditions": {
        "cast": {
            "neighbour": {"min": 0},
        },
    },
    "once": True,
    "after": [
        {
            "event": "cast_neighbour_watching",
            "option": "pop_round_and_say_hello",
            "outcome": "win",
            "in_days": [5, 14],
        },
        {
            "event": "cast_neighbour_watching",
            "option": "wave_at_the_telescope",
            "outcome": "win",
            "in_days": [5, 14],
        },
    ],
    "title": "A Turn on the Telescope",
    "description": "{neighbour} has to visit a sister and can't bear to leave the street unwatched. Since you were so friendly when you met, they're trusting you with The Telescope, a flask, and a notebook headed THINGS TO LOOK OUT FOR.",
    "options": [
        {
            "label": "Keep a faithful log",
            "description": "Times and everything.",
            "critical_success": "You catch the recycling thief red-handed: it's a fox with a system. {neighbour} is so proud they cry on the notebook.",
            "success": "A thorough log. {neighbour} reads it like a thriller.",
            "mild_success": "A good log, apart from the two-hour gap marked 'nap'.",
            "mild_failure": "Your log is mostly about one cloud.",
            "failure": "You log {neighbour}'s own sister arriving as 'suspicious person'.",
            "critical_failure": "Someone spots you spotting them and calls the police, who also want to see the log.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+M", "intelligence": "+S"},
            "failure_effects": {"social": "-S"},
            "sets": {"cast": {"neighbour": "+1"}, "rep": {"neighbours": "+1"}},
            "failure_sets": {"cast": {"neighbour": "-1"}},
        },
        {
            "label": "Point it at the stars",
            "description": "They're also neighbours, sort of.",
            "critical_success": "You find something with rings, something with a tail and, you're almost sure, something waving. Best night in ages.",
            "success": "A quiet, starry, wonderful evening.",
            "mild_success": "Mostly streetlight, but a very nice moon.",
            "mild_failure": "You leave the lens cap on for two hours and report a dark sky.",
            "failure": "The telescope sticks pointing straight up. {neighbour} takes this badly.",
            "critical_failure": "You find the sun. At dawn. With your eye.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Flip to the page about you",
            "description": "You know there is one.",
            "critical_success": "Your page says 'Nice. Keeps odd hours. Would trust with telescope.' You're unexpectedly moved.",
            "success": "It's mostly complimentary, apart from the bins.",
            "mild_success": "It's long, and fairly accurate, which is worse.",
            "mild_failure": "There's a diagram of your morning routine.",
            "failure": "It's cross-referenced with three other pages. You can't unread them.",
            "critical_failure": "You're caught reading it. {neighbour} starts you a fresh, much thicker volume.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "failure_sets": {"cast": {"neighbour": "-1"}},
        },
        {
            "label": "Lock it in the cupboard",
            "description": "People are allowed curtains.",
            "critical_success": "A peaceful week for the whole street. Three households send thank-you cards.",
            "success": "Nothing happens, unobserved. {neighbour} is none the wiser.",
            "mild_success": "{neighbour} asks why the lens is dusty.",
            "mild_failure": "The one week nobody watches is the week the bench goes missing.",
            "failure": "{neighbour} comes home early and finds it in with the hoover.",
            "critical_failure": "The cupboard shelf gives way. The telescope is now a very short telescope.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+XS"},
            "failure_sets": {"cast": {"neighbour": "-2"}},
        },
    ],
}
