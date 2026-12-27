# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fete_tombola_bath_salts [village_fete/tombola_bath_salts.py]: buy_a_strip_of_tickets on a win (in 3 days)
# --- End of story links ---

# The Bath Salts Want Out

EVENT = {
    "id": "fete_bath_salts_return",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "after": {
        "event": "fete_tombola_bath_salts",
        "option": "buy_a_strip_of_tickets",
        "outcome": "win",
        "in_days": 3,
    },
    "title": "The Bath Salts Want Out",
    "description": "The bath salts you won at the fête have been sitting there, looking at you. Today the lid has worked itself loose and the whole place smells like a great-aunt.",
    "options": [
        {
            "label": "Have a long soak",
            "description": "Use them up. All of them.",
            "critical_success": "You emerge so calm and so purple that people ask what your secret is.",
            "success": "A glorious soak. Your shoulders come down for the first time since spring.",
            "mild_success": "A nice bath, followed by twenty minutes of scrubbing a lilac ring.",
            "mild_failure": "They don't dissolve. It's like sitting on gravel that smells lovely.",
            "failure": "You turn faintly purple, and it doesn't wash off until the weekend.",
            "critical_failure": "The foam reaches the landing. You will be finding it in your socks for years.",
            "effects": {"stress": "-M"},
            "checks": {"happiness": 1},
        },
        {
            "label": "Wrap it for someone's birthday",
            "description": "The circle of life.",
            "critical_success": "They cry with joy. They had been looking for that exact tub.",
            "success": "It goes down a treat. Nobody suspects a thing.",
            "mild_success": "They say 'oh, lovely' in the voice people use for bath salts.",
            "mild_failure": "The old tombola ticket is still stuck to the bottom. They're polite about it.",
            "failure": "It was their tub. They donated it. There is a long silence.",
            "critical_failure": "It bursts in the wrapping, and the party smells of nothing but lavender until it's abandoned.",
            "effects": {"social": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Take it back to the tombola",
            "description": "It belongs with its people.",
            "critical_success": "The committee is so moved they award you an honorary rosette and a slice of cake.",
            "success": "The woman takes it back with a solemn nod. The set is complete again.",
            "mild_success": "She takes it, but makes you buy a ticket first out of habit, and you win nothing.",
            "mild_failure": "The fête's over. You carry it home again, with less lid.",
            "failure": "The committee says they can't accept an opened tub and hand it back with a leaflet.",
            "critical_failure": "You're given two more to keep it company.",
            "effects": {"happiness": "+S"},
            "checks": {"social": 1},
            "sets": {"rep": {"neighbours": "+1"}},
        },
    ],
}
