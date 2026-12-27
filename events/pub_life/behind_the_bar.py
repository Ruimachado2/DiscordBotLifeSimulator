# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   pub_relief_manager [pub_life/relief_manager.py]: pull_pints, offer_crisps_only on a win (in 6 to 16 days)
# --- End of story links ---

# An Hour Behind the Bar

EVENT = {
    "id": "pub_behind_the_bar",
    "stages": ["young_adult", "adult", "senior"],
    "title": "An Hour Behind the Bar",
    "description": "The landlord has popped out 'for five minutes' and left you the keys. A coach party of thirsty bell ringers has just pulled up.",
    "options": [
        {
            "label": "Pull pints",
            "description": "How hard can it be?",
            "critical_success": "Perfect heads on every one. The bell ringers fill the tip jar and ring a peal in your honour.",
            "success": "A brisk, tidy hour and a few tips.",
            "mild_success": "Half foam, but cheerfully served.",
            "mild_failure": "The pump wins several rounds.",
            "failure": "You flood the cellar floor with best bitter.",
            "critical_failure": "The barrel explodes. You're paying for it and wearing it.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-M"},
            "critical_failure_sets": {"flags": ["mood_soggy"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pub_behind_the_bar",
                                "option": "invent_a_cocktail",
                                "outcome": "critical_success",
                            },
                        ],
                    },
                    "success": "The bell ringers ask for a Bell Ringer's Ruin by name. A brisk hour and plenty of tips.",
                    "mild_success": "They wanted the Ruin and get half foam, cheerfully served.",
                },
            ],
        },
        {
            "label": "Invent a cocktail",
            "description": "Everything with an olive.",
            "critical_success": "The Bell Ringer's Ruin is a sensation. It goes on the board permanently, under your name.",
            "success": "They love it and order another round.",
            "mild_success": "It's drinkable if you don't look at it.",
            "mild_failure": "It curdles.",
            "failure": "It takes the varnish off the bar.",
            "critical_failure": "Six bell ringers ring nothing for a week.",
            "difficulty": "hard",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"social": "-M"},
            "critical_success_sets": {"flags": ["mood_mad_genius"]},
        },
        {
            "label": "Offer crisps only",
            "description": "Safety first.",
            "critical_success": "You arrange the crisps so artfully that nobody minds. A perfect, calm hour.",
            "success": "They munch happily until the landlord returns.",
            "mild_success": "They munch, but mutter.",
            "mild_failure": "You run out of all but prawn cocktail.",
            "failure": "There's a riot over prawn cocktail.",
            "critical_failure": "The bell ringers ring the pub bell until the whole street arrives, furious.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "pub_last_crisps",
                            },
                        ],
                    },
                    "success": "You know what people will do for a packet. You ration them firmly until the landlord returns.",
                },
            ],
        },
        {
            "label": "Put {hench} on the pumps",
            "description": "You'll supervise from a stool.",
            "critical_success": "{hench} was born for it. The bell ringers tip them so well that you both do nicely. More loyal.",
            "success": "{hench} manages beautifully and you have a lovely sit down. More loyal.",
            "mild_success": "Some foam, no disasters. {hench} is pleased to be asked. More loyal.",
            "mild_failure": "{hench} can't work the till and says you never showed them. Less loyal.",
            "failure": "{hench} takes the blame for the flood, but not happily. Less loyal.",
            "critical_failure": "The bell ringers put {hench} in the bell tower. Less loyal.",
            "effects": {
                "social": "+S",
                "money": "+S",
                "stress": "-S",
            },
            "sets": {
                "flags": [
                    "hench_loyalty_up",
                ],
            },
            "failure_sets": {
                "flags": [
                    "hench_loyalty_down",
                ],
            },
            "checks": {
                "social": 1,
            },
            "conditions": {
                "flags": [
                    "has_henchperson",
                ],
            },
        },
    ],
}
