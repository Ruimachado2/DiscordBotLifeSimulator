# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   admin_dog_walker_returns [bureaucracy/dog_walker_returns.py]: point_him_to_the_dog_rescue on a big win (in 8 to 18 days)
# --- End of story links ---

# The Man With the Spaniels

EVENT = {
    "id": "admin_man_with_spaniels",
    "title": "The Man With the Spaniels",
    "description": "The man from the council, whom you sent to the dog rescue, is coming up your path behind several spaniels. He works there at weekends now. He'd like you to see how well he's doing.",
    "after": {
        "event": "admin_dog_walker_returns",
        "option": "point_him_to_the_dog_rescue",
        "outcome": "big_win",
        "in_days": [8, 18],
    },
    "once": True,
    "options": [
        {
            "label": "Join them for a walk",
            "description": "Two legs each, except the dogs.",
            "critical_success": "A glorious morning. The spaniels adore you and he has never been happier.",
            "success": "A good long walk with only one tangle.",
            "mild_success": "You get the slow one.",
            "mild_failure": "You're wound round a lamp post.",
            "failure": "They find the pond. All of them. With you.",
            "critical_failure": "You're dragged the length of the high street on your front, then round the corner, down the steps and off the end of the pier. The spaniels have a lovely swim.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"health": "-S"},
            "deadly": "Walked at speed by nine spaniels",
        },
        {
            "label": "Give them all a biscuit",
            "description": "One each.",
            "critical_success": "Seven sits, perfectly in time. He films it and cries.",
            "success": "Very good dogs. Very good biscuits.",
            "mild_success": "One gets two.",
            "mild_failure": "They want the packet.",
            "failure": "He eats one himself, a habit he got from watching you eat yours.",
            "critical_failure": "They follow you indoors and will not be moved.",
            "difficulty": "easy",
            "effects": {"happiness": "+S", "stress": "-XS"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Tell him you're proud of him",
            "description": "From the doorway.",
            "critical_success": "He says nobody at the council ever said that, and hugs you, lead and all.",
            "success": "He goes pink and pleased.",
            "mild_success": "He says 'good boy' back, and coughs.",
            "mild_failure": "A spaniel barks over the best part.",
            "failure": "He cries, and seven spaniels join in.",
            "critical_failure": "The leads slip while he's finding a hanky.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
        },
    ],
}
