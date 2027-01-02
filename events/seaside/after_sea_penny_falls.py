# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sea_penny_falls [seaside/penny_falls.py]: feed_it_your_change on a win (in 2 to 8 days)
# May book:
#   then_sea_penny_falls [seaside/then_sea_penny_falls.py]: teach_a_child_your_technique on a win (in 2 to 8 days)
# --- End of story links ---

# Follows sea_penny_falls, when "feed_it_your_change" went well.

EVENT = {
    "id": "after_sea_penny_falls",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "sea_penny_falls",
        "option": "feed_it_your_change",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "A Taste for the Falls",
    "description": "The day the Penny Falls **actually paid something back** has stayed with you. Your pockets are jingling, your feet are on the pier and the change booth man is grinning.",
    "options": [
        {
            "label": "Have another go",
            "description": "You could win twice. Surely.",
            "critical_success": "The machine pours coins like a waterfall and you need both pockets and your hat.",
            "success": "Another pleasing clatter in your favour.",
            "mild_success": "You break about even, with style.",
            "mild_failure": "The coins wobble on the edge and stop.",
            "failure": "All your change goes in and none comes out.",
            "critical_failure": "You keep feeding it notes until the lights go off.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"mild_failure": "-XS", "failure": "-S", "critical_failure": "-M"},
        },
        {
            "label": "Teach a child your technique",
            "description": "Pass on the wisdom.",
            "critical_success": "The child wins a jackpot of plastic rings and gives you one with great ceremony. You are moved.",
            "success": "A happy lesson and a high five.",
            "mild_success": "The child is polite about your advice.",
            "mild_failure": "The child was already better than you.",
            "failure": "The child loses and blames you.",
            "critical_failure": "The child's gran has strong words about gambling lessons.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "conduct": "kind",
        },
        {
            "label": "Quit while you're ahead",
            "description": "Or close enough to ahead.",
            "critical_success": "Your iron will is rewarded: there's a note stuck to your shoe on the way out.",
            "success": "You buy chips and feel very grown up.",
            "mild_success": "You leave, looking back twice.",
            "mild_failure": "You leave, and hear a huge clatter behind you.",
            "failure": "The booth man calls after you, hurt.",
            "critical_failure": "You get as far as the door and go straight back with your bus fare.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
