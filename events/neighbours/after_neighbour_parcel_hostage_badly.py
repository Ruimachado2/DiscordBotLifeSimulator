# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   neighbour_parcel_hostage [neighbours/parcel_hostage.py]: write_a_ransom_note_back on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows neighbour_parcel_hostage, when "write_a_ransom_note_back" went badly.

EVENT = {
    "id": "after_neighbour_parcel_hostage_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "neighbour_parcel_hostage",
        "option": "write_a_ransom_note_back",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Proof It Is Still There",
    "description": "Your **ransom note back** did not save the parcel. Number 9 has now pushed a photo under your door: your parcel, or what is in it, next to today's newspaper, with a fork held close to it.",
    "options": [
        {
            "label": "Pay the biscuits",
            "description": "Midnight, by the bins",
            "critical_success": "You leave a splendid packet. Everything comes back, with a tin of shortbread and an invitation to tea.",
            "success": "A clean exchange. The fork is withdrawn.",
            "mild_success": "You get the parcel, but one corner has been nibbled.",
            "mild_failure": "They say you brought the wrong biscuits.",
            "failure": "A fox takes the ransom and they think you never came.",
            "critical_failure": "You're caught in your pyjamas among the bins and number 9 still wants two packets.",
            "effects": {"happiness": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {
                "critical_success": "-XS",
                "success": "-XS",
                "mild_success": "-XS",
                "mild_failure": "-XS",
                "failure": "-S",
                "critical_failure": "-S",
            },
        },
        {
            "label": "Knock and be nice",
            "description": "Maybe they're just lonely",
            "critical_success": "They were. You're invited in, the parcel is handed over and you gain a loyal friend with a great big biscuit tin.",
            "success": "A shy smile, a cup of tea and your parcel.",
            "mild_success": "You get it back after admiring the newspaper cuttings at length.",
            "mild_failure": "They only speak through the letterbox, in gruff voices.",
            "failure": "They deny all knowledge while wearing your new slippers.",
            "critical_failure": "They take your shoes as a second hostage.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Rescue it at night",
            "key": "mount_a_night_rescue",
            "description": "Black jumper, soft shoes",
            "critical_success": "You retrieve it from the porch in silence, leaving a calling card. Number 9 frames it in awe.",
            "success": "In and out with the parcel under your arm.",
            "mild_success": "You get it, plus a scratch from the rose bush.",
            "mild_failure": "The porch light catches you mid-tiptoe.",
            "failure": "You grab the wrong parcel and have to take it back.",
            "critical_failure": "You knock over every milk bottle, pay for the lot and fall in the pond.",
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "checks": {"fitness": 1},
            "conduct": "shifty",
            "money_lost": {"critical_failure": -90},
            "standing": {"failure": {"neighbours": "-1"}, "critical_failure": {"neighbours": "-1"}},
        },
    ],
}
