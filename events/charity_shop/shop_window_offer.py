# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   thrift_window_display [charity_shop/window_display.py]: get_in_the_window_yourself on a win (in 3 to 8 days)
# --- End of story links ---

# Follows posing in the charity shop window.

EVENT = {
    "id": "thrift_live_mannequin",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "after": {
        "event": "thrift_window_display",
        "option": "get_in_the_window_yourself",
        "outcome": "win",
        "in_days": [3, 8],
    },
    "once": True,
    "title": "A Living Shop Dummy",
    "description": "A woman from the big department store saw you in the charity shop window. She wants you to stand very still in a much bigger one.",
    "options": [
        {
            "label": "Take the job",
            "key": "take_the_booking",
            "description": "Think of the dressing gowns you'd wear.",
            "critical_success": "You don't blink for a whole afternoon. Crowds stop the traffic and the fee is doubled.",
            "success": "A very respectable day's standing. You're paid and given a scarf.",
            "mild_success": "You wobble a few times, and they pay you most of it.",
            "mild_failure": "You're put in the window with the garden tools.",
            "failure": "You sneeze during the launch of a new range.",
            "critical_failure": "You fall over like a cut tree and take all the winter clothes with you.",
            "effects": {"money": "+M", "happiness": "+S"},
            "checks": {"fitness": 1, "stress": -1},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Insist on a sitting pose",
            "description": "You're an artist, not a lamp post.",
            "critical_success": "Your armchair pose is a sensation, and you keep the armchair.",
            "success": "A comfortable few hours and a modest fee.",
            "mild_success": "You nod off, but tastefully.",
            "mild_failure": "They give you a stool with one short leg.",
            "failure": "You're found snoring, mouth open, at closing time.",
            "critical_failure": "The chair was for sale. Someone buys it with you in it.",
            "effects": {"money": "+S", "stress": "-S"},
            "checks": {"happiness": 1},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Stay loyal to the charity shop",
            "description": "One window is enough.",
            "critical_success": "The manageress is so touched she lets you pick anything, and the coat you pick has notes in the lining.",
            "success": "Your own window never looked so good.",
            "mild_success": "Nobody notices your loyalty, but you do.",
            "mild_failure": "The manageress says she'd have taken the money.",
            "failure": "The big store uses the shop dummy from next door and it's a huge hit.",
            "critical_failure": "Your loyal pose ends with you stuck in the window overnight.",
            "effects": {"happiness": "+M"},
            "checks": {"happiness": 1},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
