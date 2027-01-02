# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   cast_cook_the_napkin [cast/cook_the_napkin.py]: ask_for_the_recipe on a win (in 8 to 25 days), if its conditions hold
# --- End of story links ---

# Mrs Crumb has one portion of seconds left at school.

EVENT = {
    "id": "cast_cook_school_seconds",
    "title": "The Last Portion of Seconds",
    "stages": ["teen"],
    "weight": 2,
    "conditions": {"cast": {"cook": "met"}},
    "description": "There she is, behind the school hatch in the same hairnet. {cook} has one portion of crumble left, and you and half your year have noticed.",
    "options": [
        {
            "label": "Ask nicely",
            "description": "Manners. A bold tactic.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "cast_cook_arrives",
                                "outcome": "win",
                                "option": "offer_to_help_wash_up",
                            },
                        ],
                    },
                    "success": "'You're my washer-up,' says {cook}, and the crumble is yours, with custard, before you've finished asking.",
                    "failure": "'Washing up doesn't get you out of speaking clearly,' says {cook}, as the queue copies your wobbly 'please'.",
                },
            ],
            "critical_success": "{cook} produces a second tray from under the counter that was yours all along. You are briefly the most popular person in school.",
            "success": "The crumble is yours, with custard. {cook} says it's nice to be asked.",
            "mild_success": "You get half, and no custard. It's still a win.",
            "mild_failure": "She gives it to someone who said please twice.",
            "failure": "Your voice cracks on 'please' and the whole queue does an impression of it.",
            "critical_failure": "You call her 'Mum' by mistake in front of everyone. {cook} is mortified and so are you.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"social": "-S"},
            "sets": {"cast": {"cook": "+1"}},
            "failure_sets": {"cast": {"cook": "-1"}},
        },
        {
            "label": "Sprint for it",
            "description": "Ignore the 'no running' sign.",
            "critical_success": "You glide the length of the hall on your socks and arrive bowl first. {cook} applauds.",
            "success": "You get there first. {cook} pretends she didn't see the running.",
            "mild_success": "You get the bowl, mostly. Some of it is on your tie.",
            "mild_failure": "You're sent to the back of the queue by {cook} herself.",
            "failure": "You skid, the crumble flies and {cook} hands you the cloth.",
            "critical_failure": "You take out the hatch shutter. The school sends a bill home.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-S"},
            "failure_sets": {"cast": {"cook": "-1"}},
        },
        {
            "label": "Let someone else have it",
            "description": "Be the bigger person, on a smaller lunch.",
            "critical_success": "{cook} sees everything. She slips you a warm jam tart and whispers that you're her favourite.",
            "success": "{cook} gives you a nod and an extra bread roll. People think you're a good person.",
            "mild_success": "You get a nod. You can't eat a nod, but it's nice.",
            "mild_failure": "{cook} thinks you've gone off her crumble and is a bit short with you.",
            "failure": "You give it away with a face so tragic that {cook} takes offence.",
            "critical_failure": "You announce you're off puddings for good. {cook} takes this personally, and loudly.",
            "checks": {"happiness": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"cast": {"cook": "+2"}},
            "failure_sets": {"cast": {"cook": "-1"}},
        },
        {
            "label": "Ask for the recipe",
            "description": "Why fight over one bowl?",
            "critical_success": "{cook} teaches you the whole thing at break, including the bit she's never told anyone. It's a triumph.",
            "success": "{cook} writes it on a napkin. Your food technology marks have never been so good.",
            "mild_success": "{cook} scribbles it on a napkin in a tearing hurry. You can read most of it.",
            "mild_failure": "{cook} says it's in her head and it's staying there.",
            "failure": "You make it wrong and tell everyone it's her recipe. It gets back to her.",
            "critical_failure": "Your version sets off the fire alarm and the whole school stands in the rain, saying your name.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "academics": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"cook": "+1"}},
            "failure_sets": {"cast": {"cook": "-1"}},
        },
    ],
}
