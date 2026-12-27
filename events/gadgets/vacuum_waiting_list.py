# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   tech_vacuum_next_door [gadgets/vacuum_next_door.py]: let_it_expand on a big win (in 3 to 9 days)
# --- End of story links ---

# Follows letting the robot vacuum do next door.

EVENT = {
    "id": "tech_vacuum_waiting_list",
    "stages": ["adult", "senior"],
    "after": {
        "event": "tech_vacuum_next_door",
        "option": "let_it_expand",
        "outcome": "big_win",
        "in_days": [3, 9],
    },
    "once": True,
    "title": "The Waiting List",
    "description": "Word has got round about the robot vacuum's trip next door. There are nine names on a list by your gate, and it's reading them.",
    "options": [
        {
            "label": "Start a little business",
            "description": "You keep the diary.",
            "critical_success": "Nine houses pay up front and two add a tip.",
            "success": "A steady round and a heavier purse.",
            "mild_success": "It will only do the houses with nice rugs.",
            "mild_failure": "You double-book number four.",
            "failure": "It tells each house about the others.",
            "critical_failure": "It takes a vase off number seven's shelf, somehow, and you pay.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+L", "success": "+M", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Let it choose",
            "description": "It's the talent.",
            "critical_success": "It picks the loneliest house first, and the whole road says how kind you are.",
            "success": "It does three and is very fulfilled.",
            "mild_success": "It does one, twice.",
            "mild_failure": "It chooses nobody and they blame you.",
            "failure": "It chooses the one neighbour you were avoiding, and you have to go.",
            "critical_failure": "It goes on strike for better bags.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"rep": {"neighbours": "+1"}},
        },
        {
            "label": "Take the list down",
            "description": "It's a home appliance.",
            "critical_success": "Everyone understands, and one sends a cake for your peace.",
            "success": "The fuss dies down by Friday.",
            "mild_success": "A few still knock.",
            "mild_failure": "It puts the list back up.",
            "failure": "It sulks under the sofa and blows dust at you.",
            "critical_failure": "Nine neighbours and one vacuum are now not speaking to you.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_sets": {"rep": {"neighbours": "-1"}},
        },
    ],
}
