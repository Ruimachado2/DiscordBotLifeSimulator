# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_home_bedroom_ecosystem [home_life/after_home_bedroom_ecosystem.py]: make_it_a_nature_reserve on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Bedroom Ecosystem

EVENT = {
    "id": "home_bedroom_ecosystem",
    "stages": ["teen", "young_adult"],
    "conditions": {"living": "parents"},
    "title": "The Bedroom Ecosystem",
    "description": (
        "Your mum has told you to tidy your bedroom 'or else'. You open "
        "the door to see what you're dealing with.\n\n"
        "The floor is no longer visible. Something is growing in a mug on "
        "the desk and it has started to hum. A small cloud has formed near "
        "the ceiling. Somewhere under the bed, a sock is breathing."
    ),
    "options": [
        {
            "label": "Venture under the bed",
            "description": "That's where the problem starts.",
            "critical_success": "Under the bed you find £40, your old games console and a lost civilisation of dust bunnies who crown you their ruler and tidy up for you.",
            "success": "You find the source of the smell (a sandwich from Easter) and come out a winner, with a full bin bag.",
            "mild_success": "You find half the mess and a lot of odd socks. You lose one shoe in there, but it's progress.",
            "mild_failure": "You get stuck under the bed for an hour. Your mum leaves your tea on the carpet next to your feet.",
            "failure": "Something under the bed bites you. The doctor isn't sure what. Neither is anyone.",
            "critical_failure": "You crawl under your bed and the mess closes behind you. A search party is organised.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "stress": "-M", "money": "+S"},
            "failure_effects": {"health": -25},
            "deadly": "Lost under their own bed for good",
        },
        {
            "label": "Shove it all in the wardrobe",
            "description": "Out of sight, out of mind.",
            "critical_success": "Everything fits. The door closes. Your mum inspects, nods and gives you a fiver. The wardrobe holds. For now.",
            "success": "Your mum is fooled. The room looks lovely. The wardrobe is groaning, but quietly.",
            "mild_success": "It fits, but the wardrobe door has to be held shut with a chair. Your mum doesn't check.",
            "mild_failure": "Your mum opens the wardrobe. A wave of stuff knocks her into the hallway.",
            "failure": "The wardrobe bursts as your mum walks past. Everything comes out at once, including the humming mug.",
            "critical_failure": "The wardrobe bursts during your gran's visit. She finds things in it that nobody can ever unsee.",
            "checks": {"intelligence": 1, "stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "money_gained": {"critical_success": 5},
        },
        {
            "label": "Make it a nature reserve",
            "description": "Charge the family admission.",
            "critical_success": "Your little brother pays a pound to see the mug creature. Then his friends do. Then a man from the university. You're rich.",
            "success": "You open the bedroom as a nature reserve. Your family pays to see the humming mug. It's a hit.",
            "mild_success": "A few curious relatives pay to look. You make enough for a pizza.",
            "mild_failure": "Your mum is not amused. She charges you rent for the reserve.",
            "failure": "The council hears about it and sends an inspector. He leaves very quickly.",
            "critical_failure": "The humming mug escapes the reserve and moves into the bathroom. Nobody showers for a week.",
            "checks": {"social": 1, "intelligence": 1},
            "money_lost": {"mild_failure": "-XS"},
            "effects": {"money": "+M", "happiness": "+M"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Actually tidy it",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "home_forgotten_mug",
                            },
                        ],
                    },
                    "success": "You tidy it all, mugs first, having learned what mugs can do. Your mum is so surprised she hugs you.",
                },
            ],
            "description": "Bin bags. Music. Hours of it.",
            "critical_success": "You tidy the whole room in one go and find your long-lost favourite hoodie. Your mum takes you for pizza.",
            "success": "You tidy it all. It feels amazing. Your mum is so surprised she hugs you.",
            "mild_success": "You tidy most of it. Your mum calls it a 'good start' and doesn't mention the cloud.",
            "mild_failure": "You get distracted reading old diaries for three hours. The room is exactly the same, but you know more.",
            "failure": "You tidy it all into the hall. Your dad trips over it on his way to bed.",
            "critical_failure": "You tidy so hard you throw out your birth certificate, your passport and your brother's hamster's house. The hamster's fine. Everyone else isn't.",
            "checks": {"stress": -1, "fitness": 1},
            "money_lost": {"critical_failure": "-S"},
            "effects": {"stress": "-M", "happiness": "+M"},
        },
    ],
}
