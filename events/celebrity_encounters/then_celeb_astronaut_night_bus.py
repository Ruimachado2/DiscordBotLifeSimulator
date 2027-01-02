# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_celeb_astronaut_night_bus [celebrity_encounters/after_celeb_astronaut_night_bus.py]: keep_it_under_your_pillow on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_celeb_astronaut_night_bus, when "keep_it_under_your_pillow" went well.

EVENT = {
    "id": "then_celeb_astronaut_night_bus",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_celeb_astronaut_night_bus",
        "option": "keep_it_under_your_pillow",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "Same Bus, Same Commander",
    "description": "Sleeping on that **autograph under your pillow** has done you a lot of good. On the last bus home, who should sit down beside you, with chips, but Commander Penelope Starling.",
    "options": [
        {
            "label": "Tell her what it meant",
            "description": "Don't try to act cool.",
            "critical_success": "She goes quiet, then says she needed that. She presses her own mission badge into your hand.",
            "success": "She beams and shares the chips.",
            "mild_success": "She's touched, and gets off at the next stop.",
            "mild_failure": "You praise her so much that she pretends to sleep.",
            "failure": "You mention the pillow. It sounds worse aloud.",
            "critical_failure": "You burst into tears on her chips.",
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "conduct": "honest",
        },
        {
            "label": "Ask about rockets",
            "description": "You've been reading up.",
            "critical_success": "You solve a rocket fuel problem in two bus stops. She insists on paying you for your expert advice.",
            "success": "A marvellous chat. You learn why biscuit tins matter.",
            "mild_success": "You follow most of it.",
            "mild_failure": "Your theory involves a very large spring.",
            "failure": "You miss your stop and most of the point.",
            "critical_failure": "She takes your advice seriously and you worry all night.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": 15},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Leave her in peace",
            "description": "Even astronauts are tired.",
            "critical_success": "As she gets off she leaves a chip and a note: 'Thank you for not.' You're enormously proud.",
            "success": "A shared, companionable silence.",
            "mild_success": "She nods at you once.",
            "mild_failure": "You stare without meaning to.",
            "failure": "You hiccup the whole journey.",
            "critical_failure": "You nod off on her shoulder and dribble.",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
            "conduct": "kind",
        },
    ],
}
