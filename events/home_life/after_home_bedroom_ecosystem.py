# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   home_bedroom_ecosystem [home_life/bedroom_ecosystem.py]: make_it_a_nature_reserve on a win (in 2 to 8 days)
# --- End of story links ---

# Follows home_bedroom_ecosystem, when "make_it_a_nature_reserve" went well.

EVENT = {
    "id": "after_home_bedroom_ecosystem",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "home_bedroom_ecosystem",
        "option": "make_it_a_nature_reserve",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "conditions": {"living": "parents"},
    "title": "Wildlife on One",
    "description": "People actually paid to see your bedroom, and now a man in a khaki waistcoat wants to **film a nature documentary** in it. He is already whispering about the carpet.",
    "options": [
        {
            "label": "Let the cameras in",
            "description": "Your room, the nation's living room",
            "critical_success": "The episode wins an award and your share of it is very handsome.",
            "success": "A lovely programme. You're paid and only slightly embarrassed.",
            "mild_success": "It airs at five in the morning, but it airs.",
            "mild_failure": "He waits nine hours for the sock to move. It doesn't.",
            "failure": "His lamp dries out the whole habitat and visitors want their money back.",
            "critical_failure": "He films your underwear drawer and calls it 'the nesting site'.",
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"mild_success": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-S"},
        },
        {
            "label": "Narrate it yourself",
            "description": "Nobody knows this wilderness better",
            "critical_success": "Your hushed voice is a revelation. He offers you a job on the spot, paid in advance.",
            "success": "You narrate beautifully and learn some proper science.",
            "mild_success": "Good narration, apart from calling a crisp packet 'majestic'.",
            "mild_failure": "You get the giggles.",
            "failure": "Your mum's voice comes in halfway, asking about the cups.",
            "critical_failure": "You step back for drama and sit on the main exhibit.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-XS"},
        },
        {
            "label": "Close the reserve",
            "description": "Some places should stay wild and private",
            "critical_success": "You clear it all out, find a wad of birthday money and get your floor back.",
            "success": "The room is yours again. Peace.",
            "mild_success": "Closed, though a few visitors still knock.",
            "mild_failure": "The exhibits refuse to be moved.",
            "failure": "Clearing it takes all weekend and you strain your back.",
            "critical_failure": "The thing in the mug is rehomed to your pillow.",
            "effects": {"stress": "-M", "health": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
