# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_tech_concerned_watch [gadgets/after_tech_concerned_watch.py]: give_it_to_a_jogger on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_tech_concerned_watch, when "give_it_to_a_jogger" went well.

EVENT = {
    "id": "then_tech_concerned_watch",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_tech_concerned_watch",
        "option": "give_it_to_a_jogger",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "News From the Jogger",
    "description": "You **gave the worried watch to a jogger**, and off it went. Now the jogger is at your door, bright pink and puffing. 'It talks about you,' they say. 'Only now and then. Would you come and say hello?'",
    "options": [
        {
            "label": "Say hello to the watch",
            "description": "Be kind to an old friend.",
            "critical_success": "It beeps with pure joy, says you look well and the jogger insists on buying you breakfast.",
            "success": "A brief, warm reunion. Everyone feels better.",
            "mild_success": "It says hello, then remarks on your shoes.",
            "mild_failure": "It takes your pulse and tuts.",
            "failure": "It gets upset and will not stop vibrating.",
            "critical_failure": "It leaps at your wrist and the jogger has to prise it off with a spoon.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
        },
        {
            "label": "Join them for a jog",
            "description": "Show it how you've changed.",
            "critical_success": "You keep up easily, and both jogger and watch are astonished.",
            "success": "A gentle run and a good feeling all day.",
            "mild_success": "You manage as far as the bakery.",
            "mild_failure": "You manage as far as the gate.",
            "failure": "The watch announces your heart rate to the street.",
            "critical_failure": "You trip over your own feet and the watch rings for help, loudly.",
            "effects": {"fitness": "+M", "health": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Wave through the window",
            "description": "Best to make a clean break.",
            "critical_success": "The watch understands, flashes a little heart and moves on for good.",
            "success": "The jogger nods and trots off.",
            "mild_success": "They go, though something beeps sadly.",
            "mild_failure": "The jogger waits and runs on the spot until you come out.",
            "failure": "They leave the watch on your sill to think about.",
            "critical_failure": "The whole running club comes to reason with you.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
        },
    ],
}
