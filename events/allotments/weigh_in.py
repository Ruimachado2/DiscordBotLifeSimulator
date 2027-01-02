# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   allot_marrow_destiny [allotments/marrow_destiny.py]: feed on a win (in 2 days)
# --- End of story links ---

# Weigh-In Day

EVENT = {
    "id": "allot_weigh_in",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Weigh-In Day",
    "after": {"event": "allot_marrow_destiny", "option": "feed", "outcome": "win", "in_days": 2},
    "description": (
        "Show day. Your well-fed marrow arrives in a wheelbarrow and the tent goes quiet. "
        "The only rival is an enormous one on a velvet cushion."
    ),
    "options": [
        {
            "label": "Heave it on to the scales",
            "description": "Bend your knees.",
            "critical_success": "The scales break. You win anyway, because of the weight and because everyone wants you to.",
            "success": "First prize. A rosette, an envelope and a photograph in the local paper.",
            "mild_success": "Second place. The rosette is blue and you tell everyone blue is classier.",
            "mild_failure": "Your back goes halfway up. The marrow is highly commended and you are on the floor.",
            "failure": "You drop it. It is weighed in pieces and disqualified.",
            "critical_failure": "It slips, rolls and takes you through the side of the tent with it.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"health": -15, "happiness": "-M"},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "sets": {"flags": ["mood_smug"]},
            "deadly": "Rolled flat by their own prize marrow.",
        },
        {
            "label": "Charm the judges",
            "description": "Compliment the hats.",
            "critical_success": "The judges are so taken with you that they invent a new cup and hand it over.",
            "success": "A warm word about the chief judge's hat does wonders. You take the cup.",
            "mild_success": "They like you, but not enough for gold. A good second place.",
            "mild_failure": "You praise a hat that turns out to be hair.",
            "failure": "The judges suspect bribery, even though you only offered a biscuit.",
            "critical_failure": "You are banned from the tent, the field and the concept of marrows.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "travel_accidental_parade",
                                "option": "wave_like_royalty",
                                "outcome": "big_win",
                            }
                        ]
                    },
                    "success": "The chief judge went to the Festival of the Holy Marrow and curtseys to the Marrow Monarch. You take the cup.",
                    "failure": "You mention that you are a Marrow Monarch. The judges think you are using your title to win.",
                }
            ],
        },
        {
            "label": "Inspect the velvet cushion",
            "description": "That other marrow looks suspiciously shiny.",
            "critical_success": "It is just painted paper. You are carried round the tent on people's shoulders.",
            "success": "You find a zip. The rival is disqualified and you inherit first place.",
            "mild_success": "It is real but padded underneath. Honours are shared.",
            "mild_failure": "It is entirely genuine and you have been poking it for some minutes.",
            "failure": "You poke a hole in a perfectly honest marrow, in front of its owner.",
            "critical_failure": "The cushion, the marrow, the table and the vicar's trifle all go over together.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"social": "-M"},
        },
    ],
}
