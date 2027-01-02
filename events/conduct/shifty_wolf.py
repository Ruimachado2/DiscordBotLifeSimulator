# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_conduct_shifty_true_story [conduct/after_conduct_shifty_true_story.py]: put_a_cone_next_to_it on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# People know what they're like (known_shifty, engine/conduct.py).

EVENT = {
    "id": "conduct_shifty_true_story",
    "weight": 2,
    "once": True,
    "conditions": {"flags": ["known_shifty"]},
    "title": "This Time It's Really True",
    "description": "There's a hole in the high street. It's round, it's perfectly smooth, and it's humming. You're the only one who's seen it, it's getting bigger, and the market opens in an hour. You've told four people. All four said, '**Ooh, good one.**'",
    "options": [
        {
            "label": "Swear that it's true",
            "description": "On anything they like.",
            "conduct": "honest",
            "critical_success": "Something in your voice does it. The market opens a street over, and at ten past nine the hole takes the empty high street bench. People bring you soup for a week.",
            "success": "One person comes to look, just to prove you wrong. She runs to fetch everyone else.",
            "mild_success": "They don't believe you, but they walk round the edge, just to be careful.",
            "mild_failure": "'You're getting better at this,' they say. The hole takes a bin.",
            "failure": "Nobody comes. It takes the cheese stall, and everyone looks at you as if you'd arranged it.",
            "critical_failure": "They applaud. Then the hole takes the bandstand, and the applause stops. You'd told them, and it's your fault anyway.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"stress": 20, "social": "-S"},
            "sets": {"rep": {"neighbours": "+2"}},
        },
        {
            "label": "Tell them it's something else",
            "description": "'Free paint. Very wet. Other end of town.'",
            "conduct": "shifty",
            "critical_success": "The whole market goes to look for free paint, and there's actually some there. Nobody ever knows what you saved them from. You do.",
            "success": "They won't believe in a hole, but they'll believe in free paint. The street's empty when it matters.",
            "mild_success": "Most of them go. The rest are saved by being late.",
            "mild_failure": "They ask what colour. You say 'hole'. It falls apart from there.",
            "failure": "They stay to argue about the paint, right next to the hole.",
            "critical_failure": "They bring brushes. They bring buckets. They stand exactly where you didn't want them, and they lose everything, and they send you the bill for the buckets.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "money_lost": {"critical_failure": "-XS"},
        },
        {
            "label": "Put a cone next to it",
            "description": "A cone's word is worth more than yours.",
            "critical_success": "You put down one cone. By nine the council's put forty round it, a barrier and a man in a hut. Nobody asks a cone for proof.",
            "success": "Everyone walks round the cone. The hole hums, waits, and closes up by itself, a bit annoyed.",
            "mild_success": "The cone falls in, but it falls in very convincingly.",
            "mild_failure": "Somebody takes the cone home. It was a nice one.",
            "failure": "The hole takes the cone, and then your sleeve, and you only just get away.",
            "critical_failure": "You're found next to a hole in the road with a cone in your hand. It doesn't look like you're helping.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "choice_sets": {"rep": {"council": "+1"}},
        },
    ],
}
