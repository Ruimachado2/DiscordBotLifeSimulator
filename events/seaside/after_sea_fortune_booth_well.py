# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sea_fortune_booth [seaside/fortune_booth.py]: put_a_coin_in_anyway on a win (in 2 to 8 days)
# --- End of story links ---

# Follows sea_fortune_booth, when "put_a_coin_in_anyway" went well.

EVENT = {
    "id": "after_sea_fortune_booth_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "sea_fortune_booth",
        "option": "put_a_coin_in_anyway",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Save the Fortune Teller",
    "description": "The pier company is going to scrap **the mechanical fortune teller** who gave you a card when she was supposed to be out of order. There's a skip waiting at the end of the boards.\n\nThe card is still in your pocket. It feels a bit warm.",
    "options": [
        {
            "label": "Start a petition",
            "description": "Stand on the pier with a clipboard.",
            "critical_success": "Half the town signs, the company gives in, and she gets a fresh coat of paint. You could swear she blows you a kiss.",
            "success": "Enough names to save her. She's moved somewhere dry.",
            "mild_success": "She's saved until the end of the season.",
            "mild_failure": "You get nine signatures, four of them from the same child.",
            "failure": "The wind takes the lot into the sea, clipboard and all.",
            "critical_failure": "The company sees the fuss and brings the skip forward.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
            "checks": {"social": 1},
            "conduct": "kind",
        },
        {
            "label": "Buy her",
            "description": "She'd look nice in a corner.",
            "critical_success": "The man takes a few pounds for her and, inside the cabinet, you find a tin of old coins worth a small fortune.",
            "success": "She's yours for a modest sum, and excellent company.",
            "mild_success": "She's yours, though only the head fits through the door.",
            "mild_failure": "You pay, and then pay again for a man with a trolley.",
            "failure": "She arrives in pieces, and the eyes keep turning up.",
            "critical_failure": "You drop her on the pier. There's a bill for the boards.",
            "critical_success_effects": {"money": 900},
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+L"},
            "money_lost": {
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-M",
            },
        },
        {
            "label": "Ask her one last time",
            "description": "One more coin before the skip.",
            "critical_success": "She whirrs for a full minute and gives you advice so clear that everything seems to fall into place.",
            "success": "The card says 'Thank you for asking'. You feel you've done right.",
            "mild_success": "The card says 'Probably not'. You're not sure what about.",
            "mild_failure": "She takes the coin and does nothing, with great dignity.",
            "failure": "The card says 'Mind the skip'. You don't, quite.",
            "critical_failure": "Every card she has comes out at once, all over the pier, and you're asked to pick them up.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
        },
    ],
}
