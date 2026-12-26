# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_mystery_mushroom [food_disasters/mystery_mushroom.py]: sell_it_to_a_fancy_restaurant on a win (in 4 to 12 days)
# --- End of story links ---

# The restaurant that bought the glowing mushroom wants another.

EVENT = {
    "id": "food_more_glowing_mushrooms",
    "title": "The Chef Wants More",
    "once": True,
    "after": {
        "event": "food_mystery_mushroom",
        "option": "sell_it_to_a_fancy_restaurant",
        "outcome": "win",
        "in_days": [4, 12],
    },
    "description": "The chef is on your doorstep, faintly purple. The glowing soup is booked until spring and there is exactly none of it left. 'Where,' he whispers, 'did you find it?' Behind him, a squirrel shakes its head very slowly.",
    "options": [
        {
            "label": "Take him to the woods",
            "description": "A guided tour, for a fee.",
            "critical_success": "You find a whole ring of them, glowing like a fairground. He pays handsomely and names the soup after you a second time.",
            "success": "One more mushroom, one happy chef, one tidy envelope.",
            "mild_success": "You find a small one. He makes a very small soup.",
            "mild_failure": "You walk in circles until dark. He glows, so at least you can see.",
            "failure": "The squirrel leads you both into a bog.",
            "critical_failure": "The squirrels have been organising. It does not go well for either of you.",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"money": "+L"},
            "failure_effects": {"health": "-S", "stress": "+S"},
        },
        {
            "label": "Paint an ordinary one purple",
            "description": "Who looks closely at soup?",
            "critical_success": "He declares it even better than the first. The critics agree.",
            "success": "It passes. You pocket the money and don't look back.",
            "mild_success": "He's suspicious, but the lighting is low.",
            "mild_failure": "The paint runs. He serves a grey soup and calls it brave.",
            "failure": "He tastes it, looks at you and asks for his money back for the first one too.",
            "critical_failure": "A food critic turns purple. Everything comes back to you.",
            "checks": {"social": 1},
            "effects": {"money": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"failure": "-S"},
        },
        {
            "label": "Say the woods have closed",
            "description": "Squirrel orders.",
            "critical_success": "The squirrel drops a single acorn at your feet, which is evidently a very high honour.",
            "success": "He sighs, nods and takes up leeks.",
            "mild_success": "He goes, but leaves a torch on your house all evening.",
            "mild_failure": "He follows you on your walks for a week.",
            "failure": "He doesn't believe you and tells the town you're hoarding.",
            "critical_failure": "He camps in your garden, glowing, until Thursday.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+XS"},
        },
    ],
}
