# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_geese_bus_shelter [geese/after_geese_bus_shelter.py]: ask_politely_if_you_may on a loss (in 2 to 8 days)
#   after_geese_bus_shelter_well [geese/after_geese_bus_shelter_well.py]: ask_politely_if_you_may on a win (in 2 to 8 days)
# --- End of story links ---

# A rainstorm, a small shelter and company.

EVENT = {
    "id": "geese_bus_shelter",
    "title": "Room in the Shelter?",
    "description": "It's pouring. The only shelter for half a mile is full of geese, standing in two neat rows and staying perfectly dry. There is one gap, goose-sized.\n\nThey look at you. You drip.",
    "options": [
        {
            "label": "Ask politely if you may",
            "description": "A small cough and a smile.",
            "critical_success": "They shuffle up, fluff their feathers round you and you arrive home drier and warmer than you set out.",
            "success": "They make room. It's cosy, if a bit feathery.",
            "mild_success": "They give you half a gap. One shoulder stays dry.",
            "mild_failure": "They discuss it until the rain stops.",
            "failure": "They take a vote. You lose it.",
            "critical_failure": "Your cough sounds like a challenge. You're seen off into the worst of the downpour.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "health": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
        },
        {
            "label": "Hold your coat over the end goose",
            "description": "That one's getting wet.",
            "critical_success": "You stand in the rain keeping a goose dry. They're so impressed that they march you home under a canopy of wings.",
            "success": "The goose looks up at you for a long time, then nods. This will be remembered.",
            "mild_success": "The goose accepts it as no more than its due.",
            "mild_failure": "The wind takes your coat and the goose with it, a short way.",
            "failure": "You're soaked through and catch a sniffle for your trouble, though they saw you try.",
            "critical_failure": "The coat drops over its head. It thinks it's being kidnapped.",
            "conduct": "kind",
            "sets": {"rep": {"geese": "+2"}},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-M"},
            "critical_failure_sets": {"rep": {"geese": "-2"}},
        },
        {
            "label": "Squeeze in and elbow for room",
            "description": "First come was a while ago.",
            "critical_success": "You wedge yourself in so firmly that they accept you as furniture.",
            "success": "You get a dry spot and only mild hissing.",
            "mild_success": "You're dry, but your ankles are suffering.",
            "mild_failure": "You're ejected bottom first into a puddle.",
            "failure": "Both rows peck in unison.",
            "critical_failure": "They leave in a body, take the whole shelter's timetable with them and tell everyone.",
            "checks": {"health": 1},
            "conduct": "selfish",
            "failure_sets": {"rep": {"geese": "-2"}},
            "effects": {"health": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+M"},
        },
        {
            "label": "Run for it",
            "description": "A bit of rain never hurt.",
            "critical_success": "You run so well that you dodge most of the drops and arrive glowing.",
            "success": "A brisk, damp dash. Rather fun.",
            "mild_success": "You get there, squelching.",
            "mild_failure": "You slip on the second corner.",
            "failure": "You arrive as wet as it's possible to be.",
            "critical_failure": "You trip over a late goose coming the other way and you both go into the gutter.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Tell them where you've been",
            "description": "You've got stories now.",
            "conditions": {"flags": ["fulfilled_adventure"]},
            "critical_success": "They make room, then more room, and one holds a wing over you until the story ends.",
            "success": "They shuffle up to hear the rest. You stay bone dry.",
            "mild_success": "One goose listens. It's enough for half a shelter.",
            "mild_failure": "They've been there, and weren't impressed.",
            "failure": "They honk over the good part.",
            "critical_failure": "You mention a roast dinner you had abroad. Silence, then beaks.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": "-S"},
        },
    ],
}
