# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_freak_wet_floor_dominoes [freak_accidents/after_freak_wet_floor_dominoes.py]: film_it on a loss (in 2 to 8 days)
#   after_freak_wet_floor_dominoes_well [freak_accidents/after_freak_wet_floor_dominoes_well.py]: film_it on a win (in 2 to 8 days)
# --- End of story links ---

# Wet floor signs falling like dominoes in a shopping centre.

EVENT = {
    "id": "freak_wet_floor_dominoes",
    "title": "Caution: Wet Floor",
    "description": (
        "The shopping centre has put out a hundred little yellow 'Caution: Wet Floor' "
        "signs in one long line. You have just brushed the first one with your bag.\n\n"
        "It falls. The next one falls. Somebody says, 'Oh no.' It is going to take a "
        "while."
    ),
    "options": [
        {
            "label": "Run alongside and catch them",
            "description": "Hero of the shopping street.",
            "critical_success": "You catch every single sign in one smooth dive and stand them all up again. Shoppers gasp and the cleaner calls you 'an artist'.",
            "success": "You save most of the signs with some fast hands. The cleaner shakes your hand, a bit damply.",
            "mild_success": "You catch half of them and the rest fall into a pile. A security guard writes it all down.",
            "mild_failure": "You slip on an actually wet bit and slide into the pile. Nothing is hurt but your pride.",
            "failure": "You catch the wrong end of the line and trigger another row. Now there are two of them going.",
            "critical_failure": "You run the whole length, trip on the very last sign and slide into a perfume counter. You buy every broken bottle and everyone nearby smells something.",
            "critical_failure_effects": {"social": -20},
            "money_lost": {"critical_failure": -130},
            "checks": {"fitness": 1, "health": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"health": "-S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "freak_bath_mat_surf"}]},
                    "success": "You and slippery floors have an understanding since the bath mat. You skim alongside and save the lot.",
                    "failure": "The bath mat taught you nothing. You catch the wrong end and set off a second row.",
                },
            ],
        },
        {
            "label": "Walk away, whistling",
            "description": "You were never here.",
            "critical_success": "Nobody notices a thing and you leave with a smoothie and a clear conscience. Almost.",
            "success": "You stroll off, the signs fall in a beautiful curve and someone else gets the blame.",
            "mild_success": "You get away with just a few looks. You hear the last sign fall as you leave and feel a little guilty.",
            "mild_failure": "You are halfway to the exit when a toddler points at you and says, 'That one.'",
            "failure": "A security camera has filmed you whistling. The centre manager has you on screen.",
            "critical_failure": "You stroll off and a very long sign line follows you through the door and onto the street, still falling.",
            "checks": {"stress": -1, "social": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Own up to the cleaner",
            "conduct": "honest",
            "description": "Honesty, with a mop.",
            "critical_success": "The cleaner is so touched by the honesty that she gives you a free biscuit and the full gossip on the manager.",
            "success": "She forgives you, and you help line up the signs again. It is oddly satisfying.",
            "mild_success": "She sighs deeply and waves you away. You feel lighter and a little ashamed.",
            "mild_failure": "She tells you she wants an apology in writing. She gives you a form, and it is a long one.",
            "failure": "She says it is the fifth time this week and you are not even the fifth person. You feel like one of many.",
            "critical_failure": "You confess to the wrong person, a man selling phone cases, who gives a very long talk about trust.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "social": "+S"},
        },
        {
            "label": "Film it",
            "conduct": "selfish",
            "description": "It is, honestly, beautiful.",
            "critical_success": "Your video is shared all over the town and a local newspaper calls it 'the shopping centre's finest moment'. You get a small fee.",
            "success": "The clip is soothing and surprisingly popular. Your friends send you eleven thumbs-up.",
            "mild_success": "A decent video, a few likes and one comment that says 'wow'. Not bad at all.",
            "mild_failure": "You film your own thumb for most of it. The last three seconds are lovely, though.",
            "failure": "You drop your phone into a plant pot and rescue it, wet and sad, from a fern.",
            "critical_failure": "You film it so well that you walk into the final sign yourself. It makes it into the video, as the big ending.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+S", "happiness": "+S"},
        },
    ],
}
