# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sea_beach_beep [seaside/beach_beep.py]: make_friends_with_the_rival on a win (in 2 to 8 days)
# --- End of story links ---

# Follows sea_beach_beep, when "make_friends_with_the_rival" went well.

EVENT = {
    "id": "after_sea_beach_beep_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "sea_beach_beep",
        "option": "make_friends_with_the_rival",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Detectorists' Annual Dinner",
    "description": "The man with the much bigger detector, whom you befriended on the sand, has sent you a ticket to **the Detectorists' Annual Dinner**. Everyone brings their best find.\n\nNot everyone would call your best find a 'find'.",
    "options": [
        {
            "label": "Bring your honest best",
            "description": "A ring pull, well polished.",
            "critical_success": "The room falls silent. It's the oldest ring pull anyone has seen, and you're made a member on the spot.",
            "success": "They admire it kindly and pass you the potatoes.",
            "mild_success": "They're polite about it, at length.",
            "mild_failure": "Your friend has to explain to the table that you're new.",
            "failure": "Someone asks if it's a joke, and you eat your pudding very quietly.",
            "critical_failure": "It goes in the soup, and the chairman nearly goes with it.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "conduct": "honest",
        },
        {
            "label": "Borrow something grander",
            "description": "An old coin off your mantelpiece.",
            "critical_success": "It turns out to be worth a small fortune. A collector buys it at the table and you go home rich and admired.",
            "success": "They're very impressed. You change the subject quickly.",
            "mild_success": "It passes, though one very experienced member raises an eyebrow.",
            "mild_failure": "They want to know exactly where you dug it up. You point vaguely at the sea.",
            "failure": "It's a chocolate coin. It's warm in the room.",
            "critical_failure": "It's recognised as the chairman's own, lost last spring. The evening goes downhill.",
            "critical_success_effects": {"money": 1500},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"social": "-M", "stress": "+S"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+L"},
        },
        {
            "label": "Listen to the coil talk",
            "description": "Take notes all evening.",
            "critical_success": "You learn so much that you find a brooch on the walk home, and sell it for a tidy sum.",
            "success": "By the cheese course you understand coils. It's oddly thrilling.",
            "mild_success": "You learn a lot about one coil.",
            "mild_failure": "You nod off somewhere around the history of headphones.",
            "failure": "You ask a question and the answer lasts until the hall closes.",
            "critical_failure": "You start an argument about coils that splits the society in two.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
        },
    ],
}
