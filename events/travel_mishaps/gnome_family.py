# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   travel_souvenir_gnome_customs [travel_mishaps/souvenir_gnome_customs.py]: declare_the_gnome on a win (in 7 to 18 days)
# --- End of story links ---

# Follows the holiday gnome getting its tiny passport stamp (travel_souvenir_gnome_customs).

EVENT = {
    "id": "travel_gnome_relatives",
    "title": "The Gnome Has Sponsored a Relative",
    "description": "The smug gnome you declared at customs has been on your lawn ever since, tiny passport and all. This morning there's a second gnome beside it with a suitcase, then a third, and a form stuck to your door: they've all put you down as their sponsor.",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "after": {
        "event": "travel_souvenir_gnome_customs",
        "outcome": "win",
        "in_days": [7, 18],
        "option": "declare_the_gnome",
    },
    "options": [
        {
            "label": "Welcome the lot",
            "description": "There's room by the water barrel.",
            "critical_success": "They weed all night and fish all day. Your garden wins a prize and the smug one looks, for once, grateful.",
            "success": "They settle in politely. It's the busiest, happiest flower bed on the street.",
            "mild_success": "They're no trouble, though they've rearranged the slabs.",
            "mild_failure": "They fish in the washing-up bowl and argue about it.",
            "failure": "Eleven more arrive. One has brought a concrete mushroom the size of a shed.",
            "critical_failure": "They declare your lawn a gnome republic. You need a passport to get the bins out.",
            "effects": {"happiness": "+M"},
            "checks": {"social": 1},
            "failure_effects": {"stress": 15},
        },
        {
            "label": "Fill in the sponsorship form",
            "description": "Declare them properly, like the first one.",
            "critical_success": "The customs officer remembers you, laughs once and waves the whole family through, with a sticker each.",
            "success": "All stamped and legal. The office sends you a small thank-you payment by mistake and won't take it back.",
            "mild_success": "Approved, but only once the gnome you already have writes to say you're a good person. He takes his time.",
            "mild_failure": "The form asks each gnome's maiden name. They won't say.",
            "failure": "Refused: two of them count as farm animals used for decoration. There's a fee.",
            "critical_failure": "You've accidentally sponsored every gnome at the airport.",
            "effects": {"money": "+S", "intelligence": "+S"},
            "checks": {"intelligence": 1},
            "failure_effects": {"stress": "+XS"},
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
        },
        {
            "label": "Put them on the next bus",
            "description": "With a packed lunch. You're not a monster.",
            "critical_success": "They leave a note of thanks and one very small gold coin. The smug one stays and is, frankly, less smug.",
            "success": "Off they go, waving. The first one pretends it doesn't care.",
            "mild_success": "They miss the bus on purpose and take the next one.",
            "mild_failure": "They come back. It was a circular route.",
            "failure": "The first gnome turns its back on you and hasn't turned round since.",
            "critical_failure": "They return with a lawyer, who is also a gnome.",
            "effects": {"stress": "-M"},
            "checks": {"stress": -1},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
        },
    ],
}
