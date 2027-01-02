# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   date_borrowed_dog [dating_disasters/borrowed_dog.py]: pretend_biscuit_is_yours on a win (in 3 to 8 days)
# --- End of story links ---

# Follows passing off a borrowed spaniel as your own (date_borrowed_dog).

EVENT = {
    "id": "date_biscuit_again",
    "stages": ["young_adult", "adult"],
    "conditions": {"partner": "single"},
    "once": True,
    "title": "Can Biscuit Come?",
    "description": "Your date from the park has texted. They had a lovely time. Could you do it again on Saturday? 'And obviously bring Biscuit.' You have not seen Biscuit, or the woman at the bus stop, since.",
    "after": {
        "event": "date_borrowed_dog",
        "option": "pretend_biscuit_is_yours",
        "outcome": "win",
        "in_days": [3, 8],
    },
    "options": [
        {
            "label": "Find the woman at the bus stop",
            "description": "She can't be far. She left very quickly last time.",
            "critical_success": "She lends you Biscuit every Saturday for life and tells your date he's yours, with a wink. You start dating.",
            "success": "You get Biscuit for the afternoon. He greets you like an owner. You start dating.",
            "mild_success": "You get Biscuit, but also her other dog, who is not explained. It works. You start dating.",
            "mild_failure": "She wants to come too, and does all the talking.",
            "failure": "She's gone. You arrive with a different spaniel and your date notices at once.",
            "critical_failure": "Biscuit sees your date, then sees his owner, and leaves you standing with an empty lead.",
            "effects": {"happiness": "+L"},
            "checks": {"social": 1},
            "failure_effects": {"social": "-S", "happiness": "-S"},
            "sets": {"partner": "dating"},
        },
        {
            "label": "Come clean about Biscuit",
            "conduct": "honest",
            "description": "It was always going to end like this.",
            "critical_success": "Your date says they borrowed the coat, the confidence and the job they told you about. You start dating as yourselves.",
            "success": "Your date laughs and says they're allergic anyway. You start dating.",
            "mild_success": "They're a bit hurt, then curious about what else you've made up. You start dating, but they'll be watching you.",
            "mild_failure": "They ask if anything about you was true. You pause too long.",
            "failure": "They say it's Biscuit they wanted to see.",
            "critical_failure": "They say they can't trust a person who'd fake a spaniel, and tell the whole park.",
            "effects": {"stress": "-M", "happiness": "+M"},
            "checks": {"intelligence": 1},
            "failure_effects": {"happiness": "-M"},
            "sets": {"partner": "dating"},
        },
        {
            "label": "Say Biscuit has a cold",
            "description": "And you must stay in and nurse him.",
            "critical_success": "Your date sends soup for the dog. You eat it in peace and feel wonderful.",
            "success": "Your date says to give him a pat. You give the sofa one.",
            "mild_success": "Your date asks for a photo and accepts one of a cushion.",
            "mild_failure": "They offer to come round and help.",
            "failure": "They turn up with a dog thermometer.",
            "critical_failure": "They meet Biscuit in the street, with his real owner, looking very well indeed.",
            "effects": {"stress": "-M"},
            "checks": {"stress": -1},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
