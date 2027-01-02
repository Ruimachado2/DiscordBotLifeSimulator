# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   freak_wet_floor_dominoes [freak_accidents/wet_floor_dominoes.py]: film_it on a win (in 2 to 8 days)
# --- End of story links ---

# Follows freak_wet_floor_dominoes, when "film_it" went well.

EVENT = {
    "id": "after_freak_wet_floor_dominoes_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "freak_wet_floor_dominoes",
        "option": "film_it",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Domino Man",
    "description": "Your film of the toppling wet floor signs found its way to a gentleman who sets up dominoes for fun. He has spent a month on a run of ten thousand and wants **you, and only you, to film it**.",
    "options": [
        {
            "label": "Film it straight",
            "description": "Hold steady and let it happen.",
            "critical_success": "Every domino falls, the film is glorious and he shares a fat fee with you.",
            "success": "A lovely clip and a fair payment.",
            "mild_success": "You miss the last corner, but he's pleased.",
            "mild_failure": "Your thumb is over the lens for the best part.",
            "failure": "You were filming your own face.",
            "critical_failure": "You trip in the first ten seconds and set off the lot, unfilmed, and owe him a box of dominoes.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Suggest a finale",
            "description": "A cake at the end, tipped by the last tile.",
            "critical_success": "The last tile flicks a catapult, the cake lands on a plate and the whole town cheers you both.",
            "success": "It ends in a flag and a party popper. Perfect.",
            "mild_success": "The cake lands a bit sideways.",
            "mild_failure": "He is upset that you don't like his art plans.",
            "failure": "The finale fails to go off and you all just stand there.",
            "critical_failure": "The cake lands in his face and you pay for the cake and the glasses.",
            "effects": {"social": "+M", "intelligence": "+S"},
            "failure_effects": {"social": "-S"},
            "checks": {"social": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Ask to push the first one",
            "description": "Behind the camera is not enough.",
            "critical_success": "You push it with such feeling that he weeps and makes you an honorary toppler.",
            "success": "A satisfying tap and a marvellous run.",
            "mild_success": "It takes two goes.",
            "mild_failure": "He won't let you, and you film it in a huff.",
            "failure": "You push the wrong one and half of it goes early.",
            "critical_failure": "You sit down on the middle section by mistake and he never speaks to you again.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
        },
    ],
}
