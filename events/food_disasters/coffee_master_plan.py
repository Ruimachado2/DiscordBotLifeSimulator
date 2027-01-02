# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_one_coffee_too_many [food_disasters/one_coffee_too_many.py]: plan_your_whole_life on a win (next day)
# --- End of story links ---

# Follows a successful life plan (one_coffee_too_many).

EVENT = {
    "id": "food_coffee_master_plan",
    "title": "The Plan on the Wall",
    "description": "You find the paper napkins you wrote on while full of coffee, taped across the kitchen wall in perfect order. Calm again, you can read most of it. Step one is circled three times: BEGIN AT ONCE.",
    "followup_only": True,
    "options": [
        {
            "label": "Follow step one",
            "description": "Trust yesterday's you.",
            "critical_success": "Step one is brilliant. So is step two. By lunch your life has visibly improved and you feel like a genius.",
            "success": "It's good advice: eat breakfast, ring a friend, stand up straight. You feel great.",
            "mild_success": "Step one works. Step two is unreadable.",
            "mild_failure": "Step one is 'buy a canoe'. You get as far as looking at canoes.",
            "failure": "Step one is 'tell everyone what you really think'. It goes as you'd expect.",
            "critical_failure": "Step one is 'dig'. You dig until the water pipe stops you, and the plumber is not cheap.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+L", "intelligence": "+M"},
            "failure_effects": {"social": "-S"},
            "money_lost": {"critical_failure": -200},
        },
        {
            "label": "Sell it as modern art",
            "description": "It does look like it means something.",
            "critical_success": "A gallery buys the whole wall and asks what you were going through. 'Refills,' you say. They weep.",
            "success": "A man in a scarf pays good money for it.",
            "mild_success": "You sell three napkins to a collector of things that are almost finished.",
            "mild_failure": "A critic calls it 'a bit much'.",
            "failure": "Nobody buys it, and you've paid for the frames.",
            "critical_failure": "The critic reads it closely, finds the bit about them and writes a very long reply in the local paper.",
            "checks": {"social": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "money_lost": {"failure": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Take it down and have a nap",
            "description": "Some things are best left.",
            "critical_success": "You sleep for sixteen hours and wake up knowing exactly what you want. It isn't on the wall.",
            "success": "A lovely long nap. The napkins go in a drawer.",
            "mild_success": "You nap, but dream in arrows.",
            "mild_failure": "The tape takes half the paint with it.",
            "failure": "You lie awake wondering about step nine.",
            "critical_failure": "You throw the plan out, then spend the whole night going through the bins to get it back.",
            "difficulty": "easy",
            "checks": {"stress": -1},
            "effects": {"stress": "-L", "health": "+S"},
            "money_lost": {"mild_failure": "-XS"},
        },
    ],
}
