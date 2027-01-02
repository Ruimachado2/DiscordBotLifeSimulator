# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   sea_moat_rematch [seaside/moat_rematch.py]: out_build_him on a win (in 5 to 14 days); sabotage_the_drawbridge on a loss (in 5 to 14 days)
# --- End of story links ---

# Moat Wars

EVENT = {
    "id": "sea_moat_wars",
    "stages": ["teen", "young_adult", "adult"],
    "title": "Moat Wars",
    "description": (
        "A retired engineer three windbreaks along has built a sandcastle with working drawbridge "
        "and keeps glancing at your patch of beach. The tide is on its way."
    ),
    "options": [
        {
            "label": "Out-build him",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "sea_moat_rematch",
                                "option": "practise_in_the_garden",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "All that builder's sand has paid off. A handsome castle, and he pretends not to look.",
                    "failure": "It went better in the garden, where there was no sea.",
                },
            ],
            "description": "Turrets. Many turrets.",
            "critical_success": "Your fortress outlasts the tide and the engineer salutes you with his spade.",
            "success": "A handsome castle. He pretends not to look.",
            "mild_success": "A decent mound with a flag. It does well.",
            "mild_failure": "Your tower collapses just as he strolls past.",
            "failure": "The sea takes yours first. His still has a flag flying.",
            "critical_failure": "You dig so eagerly that you vanish to the waist, then the neck, then altogether. The tide fills in your moat. The other castle wins.",
            "deadly": "Dug a sandcastle moat so deep the sea got there first",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
        },
        {
            "label": "Sabotage the drawbridge",
            "conduct": "shifty",
            "description": "A single, well-aimed bucket.",
            "critical_success": "A perfect crime. His walls fall and the whole beach blames a wave.",
            "success": "The drawbridge is out of order. He is baffled.",
            "mild_success": "You dent a turret before losing your nerve.",
            "mild_failure": "You miss and water your own towel.",
            "failure": "He catches you bucket in hand and tells your whole row of deckchairs.",
            "critical_failure": "You trip through both castles, his windbreak and a family picnic.",
            "conditions": {"personality": {"daring": {"min": 1}}},
            "effects": {"happiness": "+L"},
            "failure_effects": {"social": "-M"},
            "sets": {"flags": ["mood_smug"]},
            "failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Join forces",
            "description": "One kingdom, two spades.",
            "critical_success": "Together you build a city with a canal system. The local paper sends a photographer.",
            "success": "A splendid joint castle and a shared flask.",
            "mild_success": "He lets you fetch water.",
            "mild_failure": "He has very firm ideas about your moat.",
            "failure": "A dispute over the gatehouse ends the alliance.",
            "critical_failure": "He says the whole thing is his, and takes your towel too.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
        {
            "label": "Recruit Marmalade",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "sea_marmalade_calls",
                                "option": "walk_her_to_the_station",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "She hasn't forgotten that you saw her safely to the station. She guards your castle until the flag is planted.",
                    "failure": "She mistakes this for another walk to the station and goes through both castles to get there.",
                },
            ],
            "description": "A donkey who is on your side.",
            "conditions": {
                "happened": [
                    {
                        "event": "sea_donkey_opinions",
                        "option": "have_a_heart_to_heart",
                        "outcome": "win",
                    }
                ]
            },
            "critical_success": "Marmalade walks once round his castle and it surrenders without a hoof laid on it.",
            "success": "She stands between your castle and the sea until the flag is planted.",
            "mild_success": "She carries one bucket and considers her work done.",
            "mild_failure": "She sits on your gatehouse.",
            "failure": "She eats your flag and his.",
            "critical_failure": "She walks through both castles to reach a man with a carrot.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Build from your winning plan",
            "description": "The one he called outstanding, or worse.",
            "critical_success": "It stands exactly as drawn. He asks you to sign the plan for him.",
            "success": "Ruler, pencil and spade agree. A very fine castle.",
            "mild_success": "It holds, though the sand hasn't read the drawing.",
            "mild_failure": "You hold the plan upside down for the first hour.",
            "failure": "The wind takes the plan out to sea.",
            "critical_failure": "He built yours first, and better.",
            "conditions": {
                "happened": [
                    {
                        "event": "sea_moat_rematch",
                        "option": "send_back_a_better_plan",
                        "outcome": "big_win",
                    },
                ],
            },
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "happiness": "+M",
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
    ],
}
