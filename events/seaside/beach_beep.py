# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_sea_beach_beep [seaside/after_sea_beach_beep.py]: make_friends_with_the_rival on a loss (in 2 to 8 days)
#   after_sea_beach_beep_well [seaside/after_sea_beach_beep_well.py]: make_friends_with_the_rival on a win (in 2 to 8 days)
# --- End of story links ---

# Beep on the Beach

EVENT = {
    "id": "sea_beach_beep",
    "title": "Beep on the Beach",
    "description": (
        "A borrowed metal detector starts screaming over an unremarkable patch of sand. "
        "A man with a much bigger detector is already walking your way."
    ),
    "options": [
        {
            "label": "Dig like mad",
            "description": "Get there first.",
            "critical_success": "A tin of old gold coins. The big-detector man removes his headphones out of respect.",
            "success": "A ring and a handful of coins. A good day.",
            "mild_success": "Some loose change and a bottle opener.",
            "mild_failure": "Ring pulls. So many ring pulls.",
            "failure": "A rusty anchor chain that goes on for ever.",
            "critical_failure": "You dig up the foundations of a beach hut, which leans, then falls.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+S"},
            "money_gained": {"critical_success": "+L", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Make friends with the rival",
            "description": "Two detectors, one flask.",
            "critical_success": "He shows you his secret spot and you split a find worth bragging about.",
            "success": "A fine chat and an even split.",
            "mild_success": "He talks about coils until the tide comes in.",
            "mild_failure": "He takes over 'just to show you'.",
            "failure": "He pockets the find and says it was a good lesson for you.",
            "critical_failure": "He reports you for beeping without a licence.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "money_gained": {"critical_success": "+M", "success": "+S"},
        },
        {
            "label": "Walk calmly the other way",
            "description": "Lure him somewhere else, then double back.",
            "critical_success": "A very clever trick. He digs up a shopping trolley while you collect the real prize.",
            "success": "He follows you, you lose him and the spot is yours.",
            "mild_success": "You find the spot again, mostly, and a few coins.",
            "mild_failure": "Now you cannot find the patch either.",
            "failure": "He never left. He waves from your hole.",
            "critical_failure": "You walk backwards into the sea to hide your tracks.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "money_gained": {"critical_success": "+M", "mild_success": "+XS"},
            "failure_sets": {"flags": ["mood_soggy"]},
        },
    ],
}
