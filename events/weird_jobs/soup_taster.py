# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_job_soup_taster [weird_jobs/after_job_soup_taster.py]: sneak_a_flask_in on a win (in 2 to 8 days)
#   after_job_soup_taster_badly [weird_jobs/after_job_soup_taster_badly.py]: sneak_a_flask_in on a loss (in 2 to 8 days)
# --- End of story links ---

# Professional Soup Taster

EVENT = {
    "id": "job_soup_taster",
    "stages": ["teen", "young_adult"],
    "title": "Professional Soup Taster",
    "description": "A factory in town has hired you as a Soup Taster, at one pound for every spoonful. Each day there are forty-two soups and one clipboard. The rule is that you must never say 'it's fine'.\n\nThe foreman has just handed you a soup with a lid.",
    "options": [
        {
            "label": "Taste it bravely",
            "description": "Spoon in, eyes closed.",
            "critical_success": "The soup is 'Tuesday's Thought'. Nobody can say why but it is perfect. The factory gives you a golden ladle.",
            "success": "You find a new soup flavour so good the foreman salutes.",
            "mild_success": "The soup is decent and you give it a six.",
            "mild_failure": "The soup is odd and you score it 'a bit odd'.",
            "failure": "The soup is mostly pepper. You cry for an hour and score it 'fire'.",
            "critical_failure": "The soup is a very, very old soup. You're carried out in your hi-vis and spend a week being ill.",
            "checks": {"health": 1},
            "effects": {"money": "+S", "happiness": "+S", "health": "-XS"},
            "critical_failure_effects": {"health": -30},
        },
        {
            "label": "Take notes like a wine expert",
            "key": "take_notes_like_a_sommelier",
            "description": "'Notes of leek, regret and carrot.'",
            "critical_success": "Your notes win a prize in a food magazine. The tin sells out in a day.",
            "success": "Your notes become the label on the tin. The factory is delighted.",
            "mild_success": "Your notes are fine. A bit too fancy.",
            "mild_failure": "Your notes make no sense but sound clever.",
            "failure": "Your notes are read aloud at the Christmas party. You are asked to stop.",
            "critical_failure": "Your notes are mistaken for a confession. Security makes you sit down and explain.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "social": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "experiences": [
                            "master_baker",
                        ],
                    },
                    "success": "A master baker knows what goes with what. Your notes end up on the tin, with a suggested loaf.",
                    "mild_success": "Your notes are mostly about which bread you'd serve it with.",
                    "failure": "Your notes say every soup needs your bread. The foreman takes it personally.",
                },
            ],
        },
        {
            "label": "Sneak a flask in",
            "description": "Skip the soup, take home a sample.",
            "critical_success": "The foreman winks and gives you a crate. You feast for days and there is plenty to share.",
            "success": "Your flask is filled with the best minestrone ever made. Soup for a week.",
            "mild_success": "You get a flask and a quiet day. Soup for tea.",
            "mild_failure": "You get away with half a flask. It is lukewarm.",
            "failure": "You spill the soup down your leg. You have a hot, damp afternoon.",
            "critical_failure": "The flask leaks onto the factory's secret recipe. You are escorted out in a small soup puddle.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"money": "-XS", "happiness": "+S"},
        },
        {
            "label": "Ask for a raise per spoon",
            "description": "Fair is fair.",
            "critical_success": "The factory doubles your rate and names a soup after you.",
            "success": "You get a decent rise. The foreman sighs but signs.",
            "mild_success": "You get a small rise and a tin of tomato.",
            "mild_failure": "You get a raise of one penny a spoon. Better than nothing.",
            "failure": "You are told the raise is in the soup. It isn't.",
            "critical_failure": "You ask for a raise in the middle of a soup tasting. The foreman pours the soup on your head, gently.",
            "checks": {"social": 1, "intelligence": 1},
            "difficulty": "hard",
            "effects": {"money": "+M", "stress": "+XS"},
        },
    ],
}
