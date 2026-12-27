# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   post_somebody_elses_parcel [post_office/somebody_elses_parcel.py]: keep_it_safe (in 2 to 5 days)
# --- End of story links ---

# Mr Flitch Calls

EVENT = {
    "id": "post_mr_flitch_calls",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "after": {
        "event": "post_somebody_elses_parcel",
        "option": "keep_it_safe",
        "outcome": "any",
        "in_days": [2, 5],
    },
    "title": "Mr Flitch Calls",
    "description": "A very small man in a very large overcoat is on your doorstep. He says his name is Flitch, and that you've been looking after something of his.",
    "options": [
        {
            "label": "Hand it over with a smile",
            "description": "All yours, Mr Flitch.",
            "critical_success": "He opens it, weeps with joy and gives you a fat envelope and a biscuit from somewhere lovely.",
            "success": "He thanks you warmly and presses a reward into your hand.",
            "mild_success": "He thanks you, then checks every seam for tampering.",
            "mild_failure": "He says it was the other way up.",
            "failure": "He says there were two parcels. There weren't.",
            "critical_failure": "The bottom drops out on the step and whatever it is flattens your gate.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "money_gained": {
                "critical_success": "+M",
                "success": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Ask to see some identification",
            "description": "You can't be too careful.",
            "critical_success": "He shows you a medal for services to parcels and, admiring your rigour, gives you its twin.",
            "success": "He produces a bus pass, a library card and a baby photo. It all checks out.",
            "mild_success": "His card says 'Flitch, probably'. You let him have it.",
            "mild_failure": "He's deeply hurt and makes a long speech about trust.",
            "failure": "You have no identification either, he points out, and he's right.",
            "critical_failure": "He calls the post office, who take his side and put you on a list.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "happiness": "+XS",
            },
            "failure_effects": {
                "social": "-S",
            },
        },
        {
            "label": "Ask what's in it",
            "description": "You've earned that much.",
            "critical_success": "He shows you. You can't describe it afterwards, but you feel marvellous for a week.",
            "success": "'Spare weather,' he says, and lets you have a sniff. It's a fine June morning.",
            "mild_success": "'Bits,' he says.",
            "mild_failure": "He tells you in a whisper you can't quite catch, and won't repeat it.",
            "failure": "He takes offence, and the parcel, and your doormat.",
            "critical_failure": "He opens it an inch and every clock in the house goes wrong. The repairs aren't cheap.",
            "difficulty": "hard",
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": ["mood_inspired"],
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
    ],
}
