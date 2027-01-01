# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   time_tuesday_loop [time_travel/tuesday_loop.py]: save_the_pie on a win (in 2 to 8 days)
# --- End of story links ---

# Follows time_tuesday_loop, when "save_the_pie" went well.

EVENT = {
    "id": "after_time_tuesday_loop_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "time_tuesday_loop",
        "option": "save_the_pie",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Pigeon Remembers",
    "description": "Since you saved that pie and got out of the endless Tuesday, or at least part of the way, **one pigeon has been following you**. It's the one that kept falling off the roof.\n\nIt seems to remember every single time.",
    "options": [
        {
            "label": "Put out crumbs",
            "description": "Make friends.",
            "critical_success": "The pigeon is so touched that it brings you a string of small shiny gifts, one of them real gold.",
            "success": "A contented bird and a pleasant new habit.",
            "mild_success": "It eats them and keeps staring.",
            "mild_failure": "It brings friends.",
            "failure": "It only wants pie crust, and complains at dawn.",
            "critical_failure": "Two hundred pigeons now live on your windowsill, and the smell is considerable.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S", "health": "-S"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Teach it to stay on roofs",
            "description": "It clearly needs help.",
            "critical_success": "It masters balance completely and performs a little bow. You've never been prouder of anything.",
            "success": "Fewer falls. A real achievement for you both.",
            "mild_success": "It manages a low wall.",
            "mild_failure": "It falls off you.",
            "failure": "You demonstrate and fall off the shed.",
            "critical_failure": "You both go off the roof. One of you can fly. On Wednesday it turns out the loop really is over.",
            "effects": {"intelligence": "+S", "stress": "-S"},
            "failure_effects": {"health": "-M", "stress": "+S"},
            "checks": {"fitness": 1},
            "deadly": "Fell off a roof teaching a pigeon to stay on it",
        },
        {
            "label": "Shoo it away",
            "description": "That day is behind you.",
            "critical_success": "It bows, flies off into the sunset and the week feels brand new, every day different.",
            "success": "It takes the hint. Blissful Thursdays ahead.",
            "mild_success": "It goes as far as next door.",
            "mild_failure": "It comes back with a look.",
            "failure": "It waits on your head.",
            "critical_failure": "It does exactly the same thing at exactly the same time every morning until you doubt the calendar.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "conduct": "selfish",
        },
    ],
}
