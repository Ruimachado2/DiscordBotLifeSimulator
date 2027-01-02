# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   job_goose_herder [weird_jobs/goose_herder.py]: earn_margaret_s_respect on a win (in 6 to 16 days)
# --- End of story links ---

# The lead goose from the walk to market remembers you fondly (job_goose_herder).

EVENT = {
    "id": "job_margaret_visits",
    "faction": "geese",
    "title": "A Yellow Feather at the Door",
    "description": "Forty geese are standing outside your front door. At the front is a goose with one yellow feather sticking up from her head. You know that feather from the walk to market. She has brought the others.\n\nShe wants something, and she believes you are the sort of person who will understand.",
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {
        "flags": [
            "-wanted_geese",
        ],
    },
    "once": True,
    "after": {
        "event": "job_goose_herder",
        "option": "earn_margaret_s_respect",
        "outcome": "win",
        "in_days": [
            6,
            16,
        ],
    },
    "options": [
        {
            "label": "Follow her",
            "description": "She's clearly going somewhere.",
            "critical_success": "She leads you to a lost purse stuffed with notes, under a hedge. The geese pretend not to see you pick it up.",
            "success": "She shows you a very good blackberry bush and a pound coin. A fine morning.",
            "mild_success": "You follow her to the market, out of habit. Both of you feel a bit silly.",
            "mild_failure": "She leads you through a stream.",
            "failure": "You lose them at the bypass and walk home alone and muddy.",
            "critical_failure": "She leads you to the Goose King, who has questions about your Christmas dinners.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "money": "+S",
                "happiness": "+S",
                "fitness": "+XS",
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
        {
            "label": "Put out all your lettuce",
            "description": "Hospitality is safest.",
            "critical_success": "She eats, considers you and honks once. Forty geese bow. The neighbours are deeply impressed.",
            "success": "A polite lunch on the doorstep. They leave it mostly clean.",
            "mild_success": "They eat the lettuce and then the doormat.",
            "mild_failure": "There isn't enough lettuce. There is never enough lettuce.",
            "failure": "They move into the hallway for two nights.",
            "critical_failure": "Rocket. You gave them rocket. The yellow feather will remember.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+S",
                "social": "+XS",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Close the curtains",
            "description": "You no longer work for her.",
            "critical_success": "She respects that you said no, and leads them away in perfect silence.",
            "success": "They honk for a bit and leave.",
            "mild_success": "They leave, apart from one who watches the window all day.",
            "mild_failure": "They honk until the neighbours come out to complain at you.",
            "failure": "They know about the bathroom window.",
            "critical_failure": "They get in through the letterbox, one at a time, for an hour.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "standing": {"mild_failure": {"neighbours": "-1"}},
        },
    ],
}
