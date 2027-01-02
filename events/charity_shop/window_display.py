# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   thrift_live_mannequin [charity_shop/shop_window_offer.py]: get_in_the_window_yourself on a win (in 3 to 8 days)
# --- End of story links ---

# Dress the Window

EVENT = {
    "id": "thrift_window_display",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Dress the Window",
    "description": "The charity shop window hasn't been changed since a royal wedding that nobody remembers. You're given two shop dummies, a box of tinsel and the freedom to do anything you like.",
    "options": [
        {
            "label": "Make it strange modern art",
            "key": "go_avant_garde",
            "description": "One shop dummy, upside down, in a colander.",
            "critical_success": "An art expert stops his car. A gallery buys the whole display and you get some of the money.",
            "success": "People are baffled and come in to ask, and then they buy things.",
            "mild_success": "It's interesting. It's mostly the colander that's interesting.",
            "mild_failure": "A small child cries and cannot stop.",
            "failure": "The upside-down one falls through the glass shelf.",
            "critical_failure": "The council declares it a public disturbance and tapes off the pavement.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": 20},
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"failure": "-XS"},
            "standing": {"critical_failure": {"council": "-1"}},
            "conditions": {"personality": {"daring": {"min": 1}}},
        },
        {
            "label": "Do a cosy tea party",
            "description": "Cardigans and china.",
            "critical_success": "It's so lovely that people queue to have their photograph taken. Takings treble.",
            "success": "A charming window. Two teapots sell before you've stepped out of it.",
            "mild_success": "Nice enough, although one dummy looks like she's had a shock.",
            "mild_failure": "Her arm falls off into the cake stand.",
            "failure": "The sun comes through and fades every cardigan.",
            "critical_failure": "Every morning the shop dummies are found in different seats, and no one wants to open the shop.",
            "effects": {"social": "+S", "happiness": "+S"},
            "checks": {"happiness": 1},
            "sets": {"rep": {"neighbours": "+1"}},
        },
        {
            "label": "Get in the window yourself",
            "description": "A living display.",
            "critical_success": "You hold still for four hours, then wink at a passer-by, who donates a whole wardrobe and a fiver for you.",
            "success": "Crowds gather. You're modelling a dressing gown and loving it.",
            "mild_success": "You hold the pose until your nose itches.",
            "mild_failure": "You fall asleep in a deckchair in full view.",
            "failure": "You sneeze and take the whole backdrop down.",
            "critical_failure": "The woman in charge goes home and the door locks behind her. You and the shop dummies spend the night there.",
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1, "fitness": 1},
            "money_gained": {"critical_success": "+S"},
            "failure_sets": {"flags": ["mood_humiliated"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "thrift_live_mannequin",
                                "option": "take_the_booking",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "After the department store, this is a rest. Crowds gather and you model a dressing gown like a professional.",
                    "mild_failure": "You're used to better windows, and doze off in a deckchair in full view.",
                },
                {
                    "conditions": {"flags": ["signed_rockstar"]},
                    "success": "Somebody recognises you from your music. Crowds gather to watch a rock star model a dressing gown.",
                    "failure": "You sneeze and take the backdrop down, and a fan sends the photo to your record label.",
                },
            ],
        },
    ],
}
