# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   sport_conker_comes_home [sports_and_competitions/conker_comes_home.py]: bury_it_in_the_churchyard on a loss (in 3 to 8 days); play_with_the_cursed_conker (in 6 to 15 days)
# --- End of story links ---

# The Conker That Cannot Lose

EVENT = {
    "id": "sport_cursed_conker",
    "stages": ["teen", "senior"],
    "title": "The Conker That Cannot Lose",
    "description": (
        "At the annual conker tournament, a hooded stranger presses a "
        "conker into your hand. It's black, glossy and humming slightly. "
        "'A 400-er,' they whisper. 'It has never lost. It does not let its owner lose either.'\n\n"
        "Then they're gone. The conker is warm. Your opponent looks nervous already."
    ),
    "options": [
        {
            "label": "Play with the cursed conker",
            "description": "Winning is winning.",
            "critical_success": "Every conker you face explodes into dust. You win the tournament, and the cursed conker rolls happily back into the woods, satisfied.",
            "success": "You go undefeated. Your opponents' conkers shatter like glass. Nobody can prove anything.",
            "mild_success": "You win, but every time you swing it you hear faint laughter. You'll sleep with the light on for a week.",
            "mild_failure": "You win round one and then the conker decides it doesn't like you. It swings itself into your knuckles.",
            "failure": "The conker wins the tournament on its own, floating, while you're held back by officials. It refuses to come home.",
            "critical_failure": "The conker absorbs your luck. For weeks afterwards, every bus leaves just as you arrive.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"stress": "+M", "health": -15},
        },
        {
            "label": "Use your own honest conker",
            "description": "Soaked in vinegar the proper way, like a decent person.",
            "critical_success": "Your humble conker beats the cursed one in the final. It cracks in half and a small grey cloud floats out, defeated.",
            "success": "You make the semi-finals fair and square and win a rosette. Your conker honour is intact.",
            "mild_success": "Quarter-finals. A good result. You keep the string as a lucky charm.",
            "mild_failure": "You're knocked out in round two by a seven-year-old who calls you 'mate'.",
            "failure": "Your conker shatters on the first swing and a bit goes in your eye. You spend the afternoon with a damp tissue.",
            "critical_failure": "Your opponent's swing misses the conker and hits you right on the forehead. You're declared the loser, and you get a big bump.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Bury it in the churchyard",
            "description": "Some things should not be played with.",
            "critical_success": "As you bury it, the clouds part and a robin lands on your shoulder. You feel lighter. Lucky, even.",
            "success": "You bury the conker under a yew tree and walk away. The humming stops. Good.",
            "mild_success": "The conker's buried, but a small tree starts growing there overnight. It's fine. It's probably fine.",
            "mild_failure": "The vicar catches you digging in the churchyard and you have a very awkward conversation about conkers.",
            "failure": "The next morning the conker is on your bedside table. It's humming louder.",
            "critical_failure": "The conker tree that grows from it drops cursed conkers on the whole village for a month. Everyone knows it was you.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": 15},
        },
    ],
}
