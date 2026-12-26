# The Posh Dinner
# A fancy dinner with real silver cutlery. For a werewolf, this is a problem.

EVENT = {
    "id": "wolf_silver_cutlery",
    "forms": ["werewolf"],
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Posh Dinner",
    "description": (
        "You've been invited to a very posh dinner in a very old house. "
        "The table is long, the candles are tall and the cutlery is solid "
        "silver. There are nine forks each.\n\n"
        "Your palms are already tingling. The soup is arriving."
    ),
    "options": [
        {
            "label": "Use the silver cutlery anyway",
            "description": "Just hold it gingerly. Like a professional.",
            "critical_success": "You eat seven courses with oven gloves on, claim it's a fashion statement and start a trend among the aristocracy.",
            "success": "Your hands sizzle a bit, but you get through the soup with dignity.",
            "mild_success": "You manage the soup and the fish, then quietly swap to a breadstick for the rest.",
            "mild_failure": "The fork sticks to your hand with a hiss. You pretend it's a party trick.",
            "failure": "The spoon burns a smiley face into your palm. You scream into the soup.",
            "critical_failure": "You pick up the fish knife and your fur catches fire. You run out of the house and into the ornamental lake.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "health": "-S"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Picked up the posh silver fish knife. Briefly, magnificently, regretted it",
        },
        {
            "label": "Eat with your hands",
            "description": "Wolves don't use forks.",
            "critical_success": "The duchess is so charmed she eats with her hands too. Soon the whole table is happily licking their fingers.",
            "success": "You eat with gusto. The host says it's 'refreshingly rustic'.",
            "mild_success": "You eat well, but you get soup in your eyebrows. Quite a lot of soup.",
            "mild_failure": "You get gravy everywhere and a butler follows you around with a cloth.",
            "failure": "You finish your plate, then lick it, then lick the duchess's plate. You aren't invited again.",
            "critical_failure": "You growl at the man who tries to take your plate away. He was the host. He calls the police.",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "manor_fork_lesson"}]},
                    "success": "You explain that a ghost has taken you through all eleven forks, and you have freely chosen none. The host is deeply impressed.",
                    "failure": "Somewhere a long way off, a butler feels it. A cold voice in your ear says 'navvy' just as you lick the duchess's plate.",
                }
            ],
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "health": "+S"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Bring your own plastic fork",
            "description": "You came prepared.",
            "critical_success": "The guests are fascinated by your 'eco-friendly cutlery'. You become the star of the dinner.",
            "success": "Nobody notices the plastic fork. You eat everything and it's delicious.",
            "mild_success": "The fork snaps on the roast potatoes, but you finish with the stump.",
            "mild_failure": "The butler confiscates your plastic fork as an insult to the house.",
            "failure": "The host makes a long speech about plastic in the oceans while looking straight at you.",
            "critical_failure": "The plastic fork melts in the hot soup, and so does your reputation.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Fake a phone call and leave",
            "description": "'Sorry, emergency, must dash.'",
            "critical_success": "You slip out, buy chips on the way home and eat them on a bench under the stars. Perfect evening.",
            "success": "You escape before the main course. A takeaway and a quiet night in.",
            "mild_success": "You get away, but you leave your coat. They post it back with a slightly cold note.",
            "mild_failure": "Your phone rings for real during your fake call. Everyone hears.",
            "failure": "The host follows you out to ask what's wrong. You're halfway up a tree.",
            "critical_failure": "You leave so fast you take the tablecloth with you, and everything on it.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-M"},
            "money_lost": {"success": "-XS", "critical_success": "-XS"},
        },
    ],
}
