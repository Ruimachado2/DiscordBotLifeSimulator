# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   radio_jingle [local_radio/jingle.py]: write_a_banger on a win (in 2 to 4 days)
# --- End of story links ---

# Your Jingle, Everywhere

EVENT = {
    "id": "radio_jingle_earworm",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Your Jingle, Everywhere",
    "description": "Your Puddle FM jingle is everywhere. The bin lorry plays it, the pelican crossing beeps it, and a queue of people would like a word with you.",
    "after": {
        "event": "radio_jingle",
        "option": "write_a_banger",
        "outcome": "win",
        "in_days": [
            2,
            4,
        ],
    },
    "options": [
        {
            "label": "Sign autographs",
            "description": "Accept your fame.",
            "critical_success": "You're asked to switch on the town's lights, with a fee and a cape.",
            "success": "You're a star of the shopping street and you love it.",
            "mild_success": "A few autographs, one of them on a cabbage.",
            "mild_failure": "Your hand cramps and someone calls you big-headed.",
            "failure": "Half the queue has come to complain.",
            "critical_failure": "You sign something that turns out to be a petition against you.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "sets": {
                "flags": ["mood_insufferable"],
            },
        },
        {
            "label": "Apologise door to door",
            "description": "Start with number one.",
            "critical_success": "The neighbours forgive you so thoroughly that they throw you a street party.",
            "success": "Most are gracious. You get tea at three houses.",
            "mild_success": "Some forgive you. One hums it at you as the door closes.",
            "mild_failure": "Every apology gets it stuck in somebody's head again.",
            "failure": "A man on the corner talks to you for an hour about money for songs.",
            "critical_failure": "You find yourself singing the apology to the same tune.",
            "effects": {
                "stress": "-S",
            },
            "sets": {
                "rep": {
                    "neighbours": "+1",
                },
            },
            "failure_sets": {
                "rep": {
                    "neighbours": "-1",
                },
            },
        },
        {
            "label": "Hide indoors with earplugs",
            "description": "Wait it out.",
            "critical_success": "In the quiet you sort your whole life out. The tune is forgotten all by itself.",
            "success": "A blissful, silent few days.",
            "mild_success": "Mostly silent, apart from the pipes humming it.",
            "mild_failure": "Your fridge has learnt it.",
            "failure": "The crowd sings under the window.",
            "critical_failure": "You can hear it through the earplugs. You may always hear it.",
            "difficulty": "easy",
            "effects": {
                "stress": "-XS",
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
    ],
}
