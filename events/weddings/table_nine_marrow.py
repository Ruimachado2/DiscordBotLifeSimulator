# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wed_table_nine [weddings/table_nine.py]: put_them_side_by_side on a big win (in 6 to 14 days)
# --- End of story links ---

# Trouble at the Allotment

EVENT = {
    "id": "wed_table_nine_marrow",
    "stages": [
        "adult",
        "senior",
    ],
    "title": "Trouble at the Allotment",
    "description": "The two you sat together at table nine took a plot side by side. Now there is one marrow growing exactly on the line, and they'd like the person who started all this to decide whose it is.",
    "after": {
        "event": "wed_table_nine",
        "option": "put_them_side_by_side",
        "outcome": "big_win",
        "in_days": [
            6,
            14,
        ],
    },
    "options": [
        {
            "label": "Cut it down the middle",
            "description": "Fair is fair.",
            "critical_success": "Your cut is so exact that they're too impressed to argue. You're sent home with chutney for the winter.",
            "success": "Half each, everyone is happy, and they're friends by teatime.",
            "mild_success": "One half is judged slightly bigger. There's muttering.",
            "mild_failure": "You cut it the wrong way. Somebody gets all the middle.",
            "failure": "They haven't spoken since the knife went in.",
            "critical_failure": "The marrow explodes. It had been waiting.",
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Declare it a joint entry",
            "description": "Both names on the card.",
            "critical_success": "It wins the village show, and your name goes on the card too, as matchmaker.",
            "success": "They agree, shyly. It's rather sweet.",
            "mild_success": "They agree, but argue about whose name goes first.",
            "mild_failure": "Putting the names in ABC order causes an argument.",
            "failure": "They both withdraw from the show and blame the seating.",
            "critical_failure": "The row spreads to every plot. The council closes the allotment gate and looks at you.",
            "effects": {
                "social": "+L",
            },
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
            "failure_effects": {
                "social": "-S",
            },
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Say you only do seating",
            "description": "Know your limits.",
            "critical_success": "They see the sense in that and settle it over a flask. Then they bring you a slice of marrow cake.",
            "success": "They shrug and sort it out themselves.",
            "mild_success": "They sort it out, eventually, loudly, on your path.",
            "mild_failure": "They leave the marrow with you until it's settled.",
            "failure": "Both now blame you, which at least they agree on.",
            "critical_failure": "The marrow is delivered to your bed at dawn.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
