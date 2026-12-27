# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wx_big_hailstone [weather/big_hailstone.py]: keep on a win (in 3 days)
# May book:
#   wx_freezer_thaw [weather/freezer_thaw.py]: knock_politely on a win (in 6 to 15 days)
# --- End of story links ---

# A Light On in the Freezer

EVENT = {
    "id": "wx_freezer_window",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "A Light On in the Freezer",
    "description": "You open the freezer for peas. The big hailstone is still there, and the tiny window in it is now lit. Something small appears to be making toast.",
    "after": {
        "event": "wx_big_hailstone",
        "option": "keep",
        "outcome": "win",
        "in_days": 3,
    },
    "options": [
        {
            "label": "Knock politely",
            "description": "With a teaspoon.",
            "critical_success": "A very small family invites you to look in, and leaves a minute gold coin on the fish fingers. It turns out to be real.",
            "success": "A tiny hand waves. Somehow your whole week feels lighter.",
            "mild_success": "A curtain twitches.",
            "mild_failure": "The light goes out. You've woken someone.",
            "failure": "A tiny voice complains about the draught for several hours.",
            "critical_failure": "They take great offence and everything else in the freezer thaws by morning.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Study it with a magnifying glass",
            "description": "For science.",
            "critical_success": "Your notes are so thorough that a journal prints them, and pays.",
            "success": "You learn that they keep a tidy house and favour marmalade.",
            "mild_success": "You learn something, but your eyebrows freeze.",
            "mild_failure": "Your breath fogs the glass each time.",
            "failure": "You leave the door open so long that the hailstone moves out in a huff, taking the peas.",
            "critical_failure": "The magnifying glass catches the kitchen light and scorches their roof. They have friends in the clouds.",
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "hard",
            "effects": {
                "intelligence": "+L",
            },
            "failure_effects": {
                "stress": "+S",
                "happiness": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
                "success": "+XS",
            },
            "money_lost": {
                "failure": "-XS",
            },
        },
        {
            "label": "Shut the door and buy new peas",
            "description": "Not your business.",
            "critical_success": "Next morning there's a tiny thank-you card and your freezer never needs defrosting again.",
            "success": "Peace all round. You sleep very well.",
            "mild_success": "You can't stop thinking about the toast.",
            "mild_failure": "You keep opening it to check.",
            "failure": "The hum at night turns into what is clearly a party.",
            "critical_failure": "They change the lock on your freezer.",
            "difficulty": "easy",
            "checks": {
                "stress": -1,
            },
            "effects": {
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_lost": {
                "mild_success": "-XS",
                "mild_failure": "-XS",
                "critical_failure": "-S",
            },
        },
    ],
}
