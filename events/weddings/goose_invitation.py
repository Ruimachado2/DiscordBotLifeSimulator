# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wed_beaks_at_the_reception [weddings/beaks_at_the_reception.py]: lay_them_extra_places on a win (in 5 to 12 days)
# May book:
#   wed_goose_egg [weddings/goose_egg.py]: go_in_your_best_hat on a win (in 6 to 14 days)
# --- End of story links ---

# Feathers Requested

EVENT = {
    "id": "wed_goose_invitation",
    "faction": "geese",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Feathers Requested",
    "description": "A card arrives, folded very precisely. Two geese are getting married, and because you once gave nine of their relatives a seat at a wedding, you are on the list.",
    "after": {
        "event": "wed_beaks_at_the_reception",
        "option": "lay_them_extra_places",
        "outcome": "win",
        "in_days": [
            5,
            12,
        ],
    },
    "options": [
        {
            "label": "Go, in your best hat",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "thrift_outranked_goose",
                                "option": "give_it_a_sensible_order",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Word of your medal has got round. A line of geese walks you proudly to the pond, and you're thanked with a polished stone.",
                    "failure": "You clap. Not even your medal can save you. You leave at speed.",
                }
            ],
            "description": "It's only polite.",
            "critical_success": "You are seated beside the goose king, who passes you the bread himself. It is not done twice in a lifetime.",
            "success": "A dignified service on the pond. You are thanked with a polished stone, larger than usual.",
            "mild_success": "You stand ankle deep for most of it, but you're nodded at kindly.",
            "mild_failure": "Your hat is larger than the bride's. There is a long, cold pause.",
            "failure": "You clap. Geese take clapping very badly. You leave at speed.",
            "critical_failure": "You say 'what a lovely pair of ducks' during the toasts. You are chased the whole way home.",
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Send a present",
            "description": "A nice sack of grain.",
            "critical_success": "They are so pleased that a single white feather is sent straight back to you, and nobody in town will queue in front of you again.",
            "success": "A thank-you note arrives, in goose, with a polished stone on top.",
            "mild_success": "The sack is accepted without a word, which is a good result.",
            "mild_failure": "It's the wrong grain. It comes back.",
            "failure": "The sack splits on their doorstep and they hold you to account for the mess.",
            "critical_failure": "You've sent sage and onion stuffing mix. Nothing more needs saying.",
            "effects": {
                "happiness": "+M",
                "money": "-XS",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Say you're washing your hair",
            "description": "Geese respect grooming.",
            "critical_success": "They respect this enormously, and send cake round anyway.",
            "success": "The excuse is accepted. You have a quiet day in.",
            "mild_success": "They accept it, after one of them checks through the window.",
            "mild_failure": "They check through the window. Your hair is very dry.",
            "failure": "Word goes round that you think you're too good for a pond.",
            "critical_failure": "Forty geese turn up to help you wash it.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
