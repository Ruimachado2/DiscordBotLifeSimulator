# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   wait_second_edition [waiting_rooms/second_edition.py]: write_your_own_leaflet on a win (in 5 to 14 days)
# --- End of story links ---

# Is It You?

EVENT = {
    "id": "wait_leaflet_rack",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Is It You?",
    "description": "The leaflet rack at the surgery holds forty leaflets. One is titled 'Is It You?' and won't say what 'it' is.",
    "options": [
        {
            "label": "Read it",
            "description": "You have to know.",
            "critical_success": "It is you, and it's good news. You walk out with your chin up and a brand new idea.",
            "success": "It turns out to be about posture. You sit up and feel taller.",
            "mild_success": "It might be you. There's a second leaflet, and it's missing.",
            "mild_failure": "You're now certain you have at least four things.",
            "failure": "It asks who's watching you read it. You can't stop looking round.",
            "critical_failure": "It ends with 'Yes.' Nothing else. You think about this all night.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["mood_inspired"]},
            "failure_sets": {"flags": ["mood_paranoid"]},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wait_leaflet_rack",
                                "option": "write_your_own_leaflet",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Halfway down you realise it quotes you. You sit up and feel taller.",
                    "failure": "It quotes your own leaflet, slightly wrong. Who is doing this? You can't stop looking round.",
                },
            ],
        },
        {
            "label": "Tidy the whole rack",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "wait_second_edition",
                                "option": "a_leaflet_about_being_kind_to_yourself",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "Forty leaflets in order, with yours at the front where it belongs.",
                    "failure": "The rack falls off the wall, and your own leaflet lands face down.",
                },
            ],
            "description": "Alphabetical order soothes.",
            "critical_success": "The practice manager is so moved that there's a small ceremony and a book token.",
            "success": "Forty leaflets in order. You feel at peace.",
            "mild_success": "Thirty-nine in order. One will not be told.",
            "mild_failure": "Someone had a system, and you've ruined it.",
            "failure": "The rack falls off the wall.",
            "critical_failure": "The rack falls off the wall and takes the wall's poster, clock and plaster with it.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "money_gained": {"critical_success": "+XS"},
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
            "failure_effects": {"stress": "+S"},
            "difficulty": "easy",
        },
        {
            "label": "Write your own leaflet",
            "description": "Slip it in at the front.",
            "critical_success": "Your leaflet on cheering up is reprinted across the county.",
            "success": "A patient reads it and laughs for the first time all week.",
            "mild_success": "It's read once and used as a bookmark.",
            "mild_failure": "Your spelling is corrected in red by a stranger.",
            "failure": "Someone follows your advice about soup too closely.",
            "critical_failure": "The council wants to know on whose authority you issued health guidance about jumping.",
            "checks": {"happiness": 1, "intelligence": 1},
            "effects": {"happiness": "+M"},
            "difficulty": "hard",
            "failure_sets": {
                "rep": {
                    "council": "-1",
                }
            },
            "failure_effects": {"stress": "+S"},
        },
    ],
}
