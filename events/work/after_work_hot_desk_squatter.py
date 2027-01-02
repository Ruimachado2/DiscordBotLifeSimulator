# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   work_hot_desk_squatter [work/hot_desk_squatter.py]: leave_a_polite_note on a win (in 2 to 8 days)
# --- End of story links ---

# Follows work_hot_desk_squatter, when "leave_a_polite_note" went well.

EVENT = {
    "id": "after_work_hot_desk_squatter",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "work_hot_desk_squatter",
        "option": "leave_a_polite_note",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {"flags": ["has_job"]},
    "title": "Another Note from the Nest",
    "description": "The hot desk squatter you **left a polite note for** hasn't forgotten you. An envelope arrives at home with a biscuit crumb in it: 'I am finally ready to meet. Come alone. Bring a mug.'",
    "options": [
        {
            "label": "Go and meet them",
            "description": "Curiosity wins.",
            "critical_success": "They turn out to be quietly rich, delightful and keen to treat you to everything.",
            "success": "A shy, lovely person. You talk for hours about lamps.",
            "mild_success": "They're nice, but don't say much.",
            "mild_failure": "They only communicate by note, even across a table.",
            "failure": "They want your mug.",
            "critical_failure": "It's three people in one long coat and they've all moved their lamps into your hall.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Write back instead",
            "description": "Keep the mystery alive.",
            "critical_success": "Your letters are so good that a publisher buys the lot and you split the money.",
            "success": "A lovely exchange of letters, and they send back a pack of biscuits.",
            "mild_success": "You trade remarks about lamps.",
            "mild_failure": "Their handwriting is still better than yours.",
            "failure": "Your reply goes to the wrong desk.",
            "critical_failure": "Your note is pinned up in public with corrections in green.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Send a mug and your regrets",
            "description": "A small gift, no visit.",
            "critical_success": "The mug comes back full of pound coins and a note: 'Perfect. No notes.'",
            "success": "They send a framed picture of a lake. It's very calming.",
            "mild_success": "They send a photo of the mug, settled in.",
            "mild_failure": "They're hurt, in small neat capitals.",
            "failure": "The mug returns in pieces.",
            "critical_failure": "They build a new nest on your doorstep, because they never give up.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-XS"},
        },
    ],
}
