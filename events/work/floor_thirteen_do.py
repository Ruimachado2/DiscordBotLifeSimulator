# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   work_floor_thirteen [work/floor_thirteen.py]: press_the_button on a win (in 10 to 30 days)
# --- End of story links ---

# Floor 13 gets in touch again (work_floor_thirteen).

EVENT = {
    "id": "work_floor_thirteen_do",
    "stages": ["young_adult", "adult"],
    "once": True,
    "conditions": {"flags": ["has_job"]},
    "after": {
        "event": "work_floor_thirteen",
        "option": "press_the_button",
        "outcome": "win",
        "in_days": [10, 30],
    },
    "title": "Floor 13 Is Having a Party",
    "description": "An envelope arrives on your desk. It is soft beige and still warm from the kettle. 'Since you came up,' it says, 'we've thought of you as one of ours. Friday. Bring the lanyard.' Below that, in pencil: 'Please.'",
    "options": [
        {
            "label": "Go up with a cake",
            "description": "It's only polite.",
            "critical_success": "Floor 13 has never been brought anything before. They weep, then vote you a member, with a small envelope every Christmas.",
            "success": "A lovely party. Everyone asks what's happening on the other floors and listens as if you were talking about the moon.",
            "mild_success": "Everyone likes the cake. The conga line goes on a bit too long.",
            "mild_failure": "They already have a cake. It's exactly the same cake. It's a quiet, strange half hour.",
            "failure": "You're put on washing up, and there are forty years of mugs.",
            "critical_failure": "The lift takes you back down on Monday. You're sure it was Friday a moment ago.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "money": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Ask what Floor 13 actually does",
            "description": "Someone ought to.",
            "critical_success": "A kind old man shows you the whole filing system of things people nearly said. You understand your boss completely.",
            "success": "'We keep things,' they say, and show you the drawer for lost biros. You find three of yours.",
            "mild_success": "You get an organisation chart. It's a circle. You take a copy.",
            "mild_failure": "Everyone goes quiet and somebody tops up your tea until you stop asking.",
            "failure": "They tell you everything. It takes until midnight and you remember none of it.",
            "critical_failure": "They hand you a form to join permanently and won't take the pen back. You escape through the stationery cupboard.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Send your apologies down the post chute",
            "description": "Some beige doors are best left shut.",
            "critical_success": "A thank-you note comes back with a voucher for the best coffee you've ever had.",
            "success": "No reply. The button doesn't appear again, and you're mostly relieved.",
            "mild_success": "A slice of cake turns up in your drawer anyway.",
            "mild_failure": "Your pigeonhole fills with balloons every morning for a week.",
            "failure": "Your emails start going missing. You know where they are going.",
            "critical_failure": "The lift stops at a floor between twelve and fourteen every time you're in it, and opens, and waits.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "difficulty": "easy",
        },
    ],
}
