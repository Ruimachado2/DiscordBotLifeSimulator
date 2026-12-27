# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   alien_returned_cow [alien_abduction/returned_cow.py]: keep_her on a win (in 6 to 15 days)
# --- End of story links ---

# Follows keeping the cow from the sky (alien_returned_cow): her old friends come to visit.

EVENT = {
    "id": "alien_daisy_stargazing",
    "title": "Daisy Is Expecting Visitors",
    "description": "Daisy, your cow from the sky, has stood in the middle of the garden since lunch with her tiny silver medal polished. She keeps looking up, then at you, then at the kettle. A faint ring of lights is forming over the shed.",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"pets": {"min": 1}},
    "once": True,
    "after": {
        "event": "alien_returned_cow",
        "option": "keep_her",
        "outcome": "win",
        "in_days": [6, 15],
    },
    "options": [
        {
            "label": "Put the kettle on",
            "description": "She clearly wants you to be a good host.",
            "critical_success": "A very old farmer from very far away steps down, drinks your tea, weeps over how well she looks and leaves you a churn that never runs out of cream.",
            "success": "Two small visitors have tea, scratch Daisy behind the ears and agree she can stay. They leave a tip under the saucer.",
            "mild_success": "They only want milk in theirs. Daisy obliges. It glows a bit.",
            "mild_failure": "They drink the tea and take the teapot as a souvenir of her new home.",
            "failure": "They inspect your garden, make a long note about the shed and tut.",
            "critical_failure": "They try to take you instead of Daisy, to see what you're like. You're back by midnight, very cross.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "money": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"mild_failure": "-XS"},
        },
        {
            "label": "Sit out with her and watch",
            "description": "Deckchair, blanket, cow.",
            "critical_success": "The lights write something slow and lovely across the sky. Daisy leans on you until it's finished. You have never slept better.",
            "success": "The lights blink, Daisy moos, the lights blink back. She seems content, and so are you.",
            "mild_success": "You nod off and wake up with a cow's chin on your head.",
            "mild_failure": "It's a long, cold wait, and she hogs the blanket.",
            "failure": "The beam misses her and takes the deckchair, with you a moment late getting out of it.",
            "critical_failure": "Daisy goes up for a catch-up and lands on your greenhouse.",
            "checks": {"stress": -1},
            "effects": {"stress": "-L", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
        },
        {
            "label": "Disguise her as a bush",
            "description": "They can't take what they can't find.",
            "critical_success": "The lights search all night, give up and leave a small apology on the lawn. Daisy is so touched she shares her best milk.",
            "success": "The ring of lights circles twice and drifts off. Daisy eats her disguise.",
            "mild_success": "It works, though she moos at the crucial moment and you have to moo along.",
            "mild_failure": "She resents the leaves and will not look at you for a day.",
            "failure": "They spot the bush with a medal on it. There is an awkward silence from above.",
            "critical_failure": "They beam up every actual bush on the street. The neighbours know exactly who to blame.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "stress": "-M"},
            "failure_effects": {"social": "-S", "stress": "+XS"},
            "standing": {"critical_failure": {"neighbours": "-2"}},
        },
    ],
}
