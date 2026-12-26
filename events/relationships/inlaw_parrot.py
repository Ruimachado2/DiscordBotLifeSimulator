# --- Story links (written by writer_tools.story_links: don't edit) ---
# Always books:
#   rel_admiral_goes_home [relationships/admiral_goes_home.py]: any option (in 7 to 14 days), if its conditions hold
# --- End of story links ---

# Your Mother-in-Law's Parrot

EVENT = {
    "id": "rel_inlaw_parrot",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"partner": "married"},
    "title": "Your Mother-in-Law's Parrot",
    "description": (
        "{partner}'s mum has gone on a cruise for three months and left you "
        "her parrot, Admiral Pickles.\n\n"
        "Admiral Pickles is ninety years old. He knows four hundred words, "
        "all of them things your mother-in-law has said about you. He says "
        "them at dinner."
    ),
    "options": [
        {
            "label": "Teach him nice things to say",
            "description": "Retrain the Admiral. Patiently.",
            "critical_success": "Admiral Pickles learns to sing your praises, in harmony. When your mother-in-law gets back, he convinces her you're wonderful.",
            "success": "The Admiral learns 'lovely' and 'well done, dear'. Dinners get much nicer.",
            "mild_success": "He learns one nice thing, but says it sarcastically. You'll take it.",
            "mild_failure": "He learns your nice phrases and mixes them with the old ones. 'Lovely... disappointment.'",
            "failure": "He learns to do your voice and uses it to order forty pizzas.",
            "critical_failure": "He learns your voice and phones your mother-in-law on the cruise to tell her exactly what you think of her.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"failure": "-M"},
        },
        {
            "label": "Win him over with snacks",
            "description": "Every bird has a price. His is grapes.",
            "critical_success": "The Admiral decides you're his favourite human. He sits on your shoulder all day and refuses to go home when the cruise ends.",
            "success": "Grapes work. The Admiral now only says nice things about you, and nasty things about the postman.",
            "mild_success": "He takes the grapes and says 'not bad' about you once. Progress.",
            "mild_failure": "He takes the grapes, then the biscuits, then your sandwich, then says something unspeakable.",
            "failure": "The Admiral bites you, takes the grapes and says your mother-in-law's catchphrase about you, twice.",
            "critical_failure": "He eats so many grapes that he becomes ill. The vet bill is huge. He blames you, loudly, to the vet.",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "rel_pet_name_leak", "within_days": 30}]},
                    "success": "Grapes work. The Admiral says nice things about you, chiefly 'Snugglebum Pie'. Your mother-in-law will have questions.",
                    "mild_failure": "He takes the grapes, then announces 'MISSING YOU, SNUGGLEBUM PIE' to the window cleaner.",
                    "failure": "The Admiral has been reading your messages. He bites you, takes the grapes and says 'Snugglebum' in your mother-in-law's voice.",
                }
            ],
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "effects": {"money": "-XS", "happiness": "+M"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Let {partner} handle their mum's bird",
            "description": "Their mum. Their bird. Their problem.",
            "critical_success": "{partner} sits the Admiral down for a serious talk. He apologises, in their mum's voice. You all laugh until dinner is cold.",
            "success": "{partner} tells the Admiral off and he behaves. You feel very looked after.",
            "mild_success": "The Admiral behaves around {partner}, mostly. When they leave the room, he whispers.",
            "mild_failure": "{partner} hears what the parrot says and quietly agrees with one bit. You both pretend they didn't.",
            "failure": "{partner} takes the parrot's side. Things are said. The parrot says them again, louder.",
            "critical_failure": "{partner} and the parrot gang up on you. You eat your dinner in the garden.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"happiness": "-M"},
        },
        {
            "label": "Record everything for evidence",
            "description": "When she gets back, she'll have to explain.",
            "critical_success": "You play the tape when she gets back. Your mother-in-law goes red, apologises properly, and bakes you a cake every week from then on.",
            "success": "The recordings make your mother-in-law blush. She's much nicer to you now.",
            "mild_success": "She listens, shrugs and says 'well, he's not wrong about the shoes'. Slightly better.",
            "mild_failure": "Half the recordings are just the parrot doing the microwave noise. You look petty.",
            "failure": "She says the parrot came up with it all himself. The parrot nods.",
            "critical_failure": "Your phone's full of parrot. You accidentally send the whole lot to the family group chat.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"social": "-M", "stress": "+S"},
        },
    ],
}
