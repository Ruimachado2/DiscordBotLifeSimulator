# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   post_stamp_society [post_office/stamp_society.py]: start_a_collection on a win (in 5 to 14 days)
# --- End of story links ---

# The Upside-Down Stamp

EVENT = {
    "id": "post_upside_down_stamp",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Upside-Down Stamp",
    "description": "You've bought a book of stamps, and on one of them the lighthouse is printed upside down. The man behind you has gone very pale.",
    "options": [
        {
            "label": "Sell it to him",
            "description": "He's already got his wallet out.",
            "critical_success": "A bidding war breaks out in the queue. You walk away with a thick wad and your head held high.",
            "success": "He pays you a tidy sum and cradles it out of the shop.",
            "mild_success": "He haggles you down to the price of a decent sandwich.",
            "mild_failure": "He only wants to look at it, for an hour.",
            "failure": "You hand it over and he runs.",
            "critical_failure": "He pays with a cheque signed by a duck, and takes the whole book.",
            "checks": {
                "social": 1,
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+S",
            },
            "money_gained": {
                "critical_success": "+L",
                "success": "+M",
                "mild_success": "+XS",
            },
            "money_lost": {
                "critical_failure": "-XS",
            },
        },
        {
            "label": "Start a collection",
            "description": "One stamp is a fluke. Two is a hobby.",
            "critical_success": "Your album wins a regional rosette, with a cheque attached, and grown collectors call you sir or madam.",
            "success": "You find it soothing. Tweezers, hush, little perforations.",
            "mild_success": "You collect eleven ordinary stamps and feel fine about it.",
            "mild_failure": "You sneeze during the sorting.",
            "failure": "The stamp sticks to your sleeve and goes out with the washing.",
            "critical_failure": "You spend a fortune on an upside-down stamp that is simply stuck on upside down.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
                "stress": "-S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "critical_failure": "-M",
            },
        },
        {
            "label": "Just post a letter with it",
            "description": "It's a stamp. It stamps.",
            "critical_success": "The sorting office is so moved by your recklessness that they send the letter by golden van and name a shelf after you.",
            "success": "The letter arrives in a single hour, upside down but perfect.",
            "mild_success": "It arrives, after a detour through Norway.",
            "mild_failure": "The man from the queue follows the postbox about, weeping.",
            "failure": "The letter is delivered to you, upside down, with a charge.",
            "critical_failure": "The lighthouse rights itself in protest and the postbox catches light. You're billed for the postbox.",
            "difficulty": "easy",
            "effects": {
                "happiness": "+S",
            },
            "money_lost": {
                "failure": "-XS",
                "critical_failure": "-S",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "post_postcard_from_1974",
                                "option": "write_back",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "You write to Pearl on it. The letter arrives in a single hour, fifty years early.",
                },
            ],
        },
    ],
}
