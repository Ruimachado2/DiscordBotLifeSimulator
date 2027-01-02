# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   fete_bath_salts_return [village_fete/bath_salts_return.py]: buy_a_strip_of_tickets on a win (in 3 days)
# --- End of story links ---

# The Tombola of Endless Bath Salts

EVENT = {
    "id": "fete_tombola_bath_salts",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Tombola of Endless Bath Salts",
    "description": "The fête tombola has forty-one prizes on the table, and thirty-nine of them are the same tub of lavender bath salts. The woman running it rattles the drum at you, hopefully.",
    "options": [
        {
            "label": "Buy a strip of tickets",
            "description": "There must be a chance of winning one of the other two.",
            "critical_success": "Five winning tickets. You walk off with a tower of bath salts and the respect of the whole queue.",
            "success": "A winner! It's bath salts, a very handsome tub of them.",
            "mild_success": "You win bath salts with a cracked lid. A win is a win.",
            "mild_failure": "Every ticket is blank, though the woman feels sorry for you and tells nobody.",
            "failure": "Every ticket ends in a three. Nothing ending in three has won for many years.",
            "critical_failure": "You drop the drum. You spend the afternoon on your knees refolding tickets while people watch.",
            "effects": {"money": "-XS", "happiness": "+S"},
            "checks": {"happiness": 1},
        },
        {
            "label": "Offer to turn the drum",
            "description": "Help out, keep an eye on the good prizes.",
            "critical_success": "You spin with such style that the tombola sells out. The committee insists you take a share of the money.",
            "success": "You're a natural. People buy tickets just to watch you wind.",
            "mild_success": "You spin well enough, if a bit fast. One ticket is now in the hedge.",
            "mild_failure": "Your arm gives out after ten minutes, and you're given the job of minding the bath salts.",
            "failure": "The handle comes off. You're holding it when the vicar looks round.",
            "critical_failure": "The drum rolls off its stand, down the field and into the duck race.",
            "effects": {"social": "+S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "fete_bath_salts_return",
                                "option": "take_it_back_to_the_tombola",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The woman remembers who brought a tub back. She hands you the handle like it's very precious, and you're a natural.",
                    "failure": "The handle comes off. 'And we trusted you,' says the woman, 'after the tub.'",
                }
            ],
        },
        {
            "label": "Ask where the bath salts came from",
            "description": "Thirty-nine tubs don't just happen.",
            "critical_success": "She tells you everything: a lorry, a roadside parking spot and a man called Lavender Len. You've never had a better gossip.",
            "success": "It turns out the same tubs have been donated back every year since 1996. You feel you've learnt something.",
            "mild_success": "She says 'here and there'. She does wink, though.",
            "mild_failure": "She talks about her hip for twenty minutes instead.",
            "failure": "She thinks you're accusing her of something, and says so over the loudspeaker by accident.",
            "critical_failure": "The committee sticks together. You're no longer allowed within ten feet of the drum.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "checks": {"social": 1},
            "sets": {"rep": {"neighbours": "+1"}},
            "failure_sets": {"rep": {"neighbours": "-1"}},
        },
    ],
}
