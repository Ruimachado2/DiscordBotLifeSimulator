# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_neighbour_wind_chime_arms_race [neighbours/after_neighbour_wind_chime_arms_race.py]: go_and_mediate_in_person on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_neighbour_wind_chime_arms_race, when "go_and_mediate_in_person" went well.

EVENT = {
    "id": "then_neighbour_wind_chime_arms_race",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_neighbour_wind_chime_arms_race",
        "option": "go_and_mediate_in_person",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Peacemaker",
    "description": "You did some good in the fountain war. Now the road after that has written to you: theirs is **an argument about garden gnomes**, and they've heard you're the person to help.",
    "options": [
        {
            "label": "Hear both sides",
            "description": "A pot of tea each",
            "critical_success": "By teatime the gnomes are all facing each other like old friends, and the grateful road collects money for you.",
            "success": "A fair settlement and a plate of biscuits.",
            "mild_success": "One gnome moves. It's progress.",
            "mild_failure": "They talk about fishing rods for hours.",
            "failure": "You lean back and behead a gnome.",
            "critical_failure": "Both sides unite against you, and you pay for the gnome you stepped on.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"mild_failure": "-XS", "failure": "-S", "critical_failure": "-S"},
        },
        {
            "label": "Draw a gnome boundary",
            "description": "Lines and pegs",
            "critical_success": "Your map is so clever that the local council asks for a copy and pays for it.",
            "success": "The pegs go in and the peace holds.",
            "mild_success": "Both accept it, grumbling.",
            "mild_failure": "The gnomes are over the line by morning.",
            "failure": "You peg through a hose.",
            "critical_failure": "You redraw it so badly that three gardens now want the same patch.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Send the spoon",
            "description": "Let it speak for you",
            "critical_success": "One tink, and the whole road falls silent. They return it with a hamper and great reverence.",
            "success": "It works its modest magic.",
            "mild_success": "It calms one side.",
            "mild_failure": "They think it's for stirring.",
            "failure": "It goes missing among the gnomes for a week.",
            "critical_failure": "A gnome ends up through a window with the spoon in its hand.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
