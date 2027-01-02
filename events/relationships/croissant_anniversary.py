# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   rel_love_in_aisle_five [relationships/love_in_aisle_five.py]: any option except let_them_have_it on a win (in 3 to 6 days)
# --- End of story links ---

# Days after the last croissant started something.

EVENT = {
    "id": "rel_croissant_anniversary",
    "stages": ["teen", "young_adult", "adult"],
    "conditions": {
        "partner": ["dating", "married"],
    },
    "once": True,
    "after": [
        {
            "event": "rel_love_in_aisle_five",
            "option": "offer_to_share_it",
            "outcome": "win",
            "in_days": [3, 6],
        },
        {
            "event": "rel_love_in_aisle_five",
            "option": "challenge_them_to_a_duel",
            "outcome": "win",
            "in_days": [3, 6],
        },
        {
            "event": "rel_love_in_aisle_five",
            "option": "write_a_poem_on_the_receipt",
            "outcome": "win",
            "in_days": [3, 6],
        },
    ],
    "title": "The Croissant Run",
    "description": "{partner} wakes you early. 'It's been a while since the bakery,' they say. They would like to mark the occasion. There is only one croissant left in the whole town, and they've heard someone else is after it.",
    "options": [
        {
            "label": "Sprint to the bakery together",
            "description": "Same tongs, same spot.",
            "critical_success": "You reach the tongs together, exactly as before. The shop's radio finds its violin. The baker gives you the croissant free, for romance.",
            "success": "You get there first and split it on a bench outside. It tastes even better.",
            "mild_success": "You get the croissant, slightly trodden on. Still counts.",
            "mild_failure": "You're second in the queue. You share a sausage roll and pretend.",
            "failure": "A stranger reaches it at the same moment as {partner}. Their hands touch. You do not care for this.",
            "critical_failure": "You trip in aisle five and take the whole bread stand with you. The tongs are never seen again.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Bake one at home",
            "description": "How hard can all those thin layers be?",
            "critical_success": "Eighty layers, golden and perfect. {partner} goes very quiet and then very affectionate.",
            "success": "It's more of a bun, but {partner} eats every crumb.",
            "mild_success": "It's edible, in the middle.",
            "mild_failure": "You produce a flat, buttery sheet. You call it a map of where you met.",
            "failure": "The smoke alarm sings the violin part.",
            "critical_failure": "The oven door falls off and the dough escapes across the floor, still rising.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "money": "-XS"},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Recreate the first meeting",
            "description": "You remember exactly how it went. So do they, but differently.",
            "critical_success": "You act out the whole thing in the shop. The staff join in. Someone films it and cries.",
            "success": "You each get half of it wrong and agree the new version is better.",
            "mild_success": "It's sweet, until you argue about who had the tongs.",
            "mild_failure": "{partner} remembers it in great detail. You remember there was a floor.",
            "failure": "The security guard remembers you too, and not fondly.",
            "critical_failure": "You reach for a croissant and grab a stranger's hand. {partner} watches the violin start again.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Stay in bed and order toast",
            "description": "Romance is also not moving.",
            "critical_success": "Toast, tea, crumbs and nowhere to be. You both agree this is the real anniversary.",
            "success": "A lazy, lovely morning.",
            "mild_success": "The toast is cold but the company is warm.",
            "mild_failure": "{partner} says toast is fine in a voice that means croissant.",
            "failure": "The crumbs are everywhere. {partner} says that's what you get for being romantic.",
            "critical_failure": "The delivery brings one croissant, for next door.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
