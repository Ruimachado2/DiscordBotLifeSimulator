# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   park_duck_rota [the_park/duck_rota.py]: smuggle_them_a_crust on a big loss (in 4 to 10 days)
# May book:
#   park_pond_patrol [the_park/pond_patrol.py]: volunteer_to_patrol_the_pond on a big win (in 5 to 14 days)
# --- End of story links ---

# The keeper reviews the crust business.

EVENT = {
    "id": "park_small_book_review",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Very Small Book",
    "after": {
        "event": "park_duck_rota",
        "option": "smuggle_them_a_crust",
        "outcome": ["failure", "critical_failure"],
        "in_days": [4, 10],
    },
    "description": "The park keeper has been through his very small book and found your name, from the business with the crust. There is to be a review. He has brought a folding table to the pond, and the ducks have brought themselves.",
    "options": [
        {
            "label": "Plead your case",
            "description": "Say it was only one crust.",
            "critical_success": "You speak so movingly of hunger that the keeper weeps, tears out the page and lets the ducks eat it.",
            "success": "He hears you out and crosses your name through with a ruler.",
            "mild_success": "Your name is crossed out in pencil. He keeps the pencil where he can see it.",
            "mild_failure": "He underlines your name while you're still talking.",
            "failure": "You say 'it was barely a crust' and he writes down 'barely'.",
            "critical_failure": "Your speech is so bad that he starts you a second book.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": 15},
            "sets": {"rep": {"council": "+1"}},
        },
        {
            "label": "Volunteer to patrol the pond",
            "description": "From rule breaker to guard.",
            "critical_success": "Not one crumb gets past you all afternoon. The keeper gives you an armband and the ducks, grudgingly, a salute.",
            "success": "You turn back three loaves and a crumpet. Your debt to the pond is paid.",
            "mild_success": "You stop most of the bread. A toddler gets through.",
            "mild_failure": "A goose offers you a bribe and you take rather too long to refuse it.",
            "failure": "You confiscate a man's lunch. It wasn't for the ducks.",
            "critical_failure": "The ducks take you hostage until somebody produces a bun.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+S"},
            "sets": {"rep": {"council": "+1"}},
            "failure_sets": {"rep": {"council": "-1"}},
        },
        {
            "label": "Don't turn up",
            "description": "He can review an empty chair.",
            "critical_success": "He reviews the empty chair, finds it blameless and closes the matter.",
            "success": "Nothing more is ever said about it.",
            "mild_success": "You go the long way round the pond for a while.",
            "mild_failure": "A duck follows you home with an official letter.",
            "failure": "The review goes ahead without you. You do not do well.",
            "critical_failure": "Your name is copied into the big book.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_sets": {"rep": {"council": "-1"}},
        },
    ],
}
