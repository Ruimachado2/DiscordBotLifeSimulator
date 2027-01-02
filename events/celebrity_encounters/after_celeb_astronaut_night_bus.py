# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   celeb_astronaut_night_bus [celebrity_encounters/astronaut_night_bus.py]: ask_for_her_autograph on a win (in 2 to 8 days)
# May book:
#   then_celeb_astronaut_night_bus [celebrity_encounters/then_celeb_astronaut_night_bus.py]: keep_it_under_your_pillow on a win (in 2 to 8 days)
# --- End of story links ---

# Follows celeb_astronaut_night_bus, when "ask_for_her_autograph" went well.

EVENT = {
    "id": "after_celeb_astronaut_night_bus",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "celeb_astronaut_night_bus",
        "option": "ask_for_her_autograph",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "People Want Your Autograph",
    "description": "You **got Commander Penelope Starling's autograph** on the night bus, and everyone has heard. A very keen collector from the Little Bracing Space Society wants to buy it from you.",
    "options": [
        {
            "label": "Sell it",
            "description": "Every signature has a price",
            "critical_success": "He gets so excited that he keeps raising his own offer. You walk away grinning with far more money than you hoped for.",
            "success": "A handsome sum and a warm handshake.",
            "mild_success": "A fair price, plus a badge.",
            "mild_failure": "He argues the price down to a few coins.",
            "failure": "He says it's smudged and only pays you in tokens for your trouble.",
            "critical_failure": "His cheque is worthless and the autograph has gone.",
            "critical_success_effects": {"money": 350},
            "effects": {"social": "+S"},
            "failure_effects": {"stress": "+S", "happiness": "-M"},
            "conduct": "selfish",
            "money_gained": {
                "critical_success": "+L",
                "success": "+M",
                "mild_success": "+S",
                "mild_failure": "+XS",
            },
        },
        {
            "label": "Show it off at the Society",
            "description": "Keep it, share it",
            "critical_success": "They make you an honorary member and name a small crater on their model after you.",
            "success": "A marvellous evening of tinfoil and stories.",
            "mild_success": "Pleasant, though the slide show is long.",
            "mild_failure": "Nobody believes it's real.",
            "failure": "Somebody spills cocoa on it.",
            "critical_failure": "You're challenged by a rival collector and knock over the model solar system.",
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"happiness": "-M", "stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Keep it under your pillow",
            "description": "Yours and yours alone",
            "critical_success": "You dream of the Moon every night and wake brimming with purpose.",
            "success": "You sleep beautifully.",
            "mild_success": "It's a bit crinkly, but still lovely.",
            "mild_failure": "You lose it for two days and panic.",
            "failure": "You dribble on it.",
            "critical_failure": "It goes through the washing machine and comes out as a small white lump.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"happiness": "-M"},
        },
    ],
}
