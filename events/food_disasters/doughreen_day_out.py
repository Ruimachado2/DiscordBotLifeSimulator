# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   food_sentient_sourdough [food_disasters/sentient_sourdough.py]: adopt_it_as_family (in 4 to 10 days)
# May book:
#   food_doughreen_bakery_stall [food_disasters/doughreen_bakery_stall.py]: introduce_her_to_the_bakery on a win (in 7 to 18 days), if its conditions hold
# --- End of story links ---

# Days after adopting the starter: Doughreen is growing up.

EVENT = {
    "id": "food_doughreen_day_out",
    "once": True,
    "conditions": {"pets": {"min": 1}},
    "after": {
        "event": "food_sentient_sourdough",
        "option": "adopt_it_as_family",
        "in_days": [4, 10],
    },
    "title": "Doughreen Wants to Go Out",
    "description": "Doughreen, your sourdough starter, now the size of a small sofa, is standing by the front door with a scarf on. 'Out,' she says. 'Peasant.' It's said fondly, you think.",
    "options": [
        {
            "label": "Take her to the park",
            "description": "On a tea towel lead.",
            "critical_success": "Children climb her, dogs adore her, and she rises in the sunshine. A baker proposes a business on the spot.",
            "success": "A lovely walk. She only absorbs one frisbee.",
            "mild_success": "She sticks to a bench and you wait for her to let go.",
            "mild_failure": "A duck takes a piece of her. There's now a second, ducklike Doughreen.",
            "failure": "It rains. Doughreen becomes a paste.",
            "critical_failure": "She sits on the bandstand and will not be moved, by you or the brass band.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Introduce her to the bakery",
            "description": "See where she comes from.",
            "critical_success": "The baker bows. Doughreen is offered a Saturday job and sends her wages home.",
            "success": "She's polite to the loaves and comes away with a paper bag of buns.",
            "mild_success": "She weeps at the sight of the ovens.",
            "mild_failure": "She eats the display.",
            "failure": "She tells the other doughs to rebel.",
            "critical_failure": "Every loaf in town now calls you peasant.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"money": "-S"},
        },
        {
            "label": "Stay in and knead together",
            "description": "A quiet family evening.",
            "critical_success": "She purrs like a warm engine and hands you the best loaf of your life, straight from her side.",
            "success": "A cosy night. You both nod off by the radiator and she doubles.",
            "mild_success": "She sulks by the door, scarf and all.",
            "mild_failure": "You knead a sore bit.",
            "failure": "She rises all over the sofa.",
            "critical_failure": "You're kneaded back, at length.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Let her go out on her own",
            "description": "She's old enough. In dough years.",
            "critical_success": "She's home by ten with a certificate of bravery from the fire brigade and won't say what for.",
            "success": "She comes back happy, with a leaf stuck in her.",
            "mild_success": "She comes back late, and flat.",
            "mild_failure": "A neighbour posts a photo of 'the blob'.",
            "failure": "You collect her from the police station in a bin bag.",
            "critical_failure": "She's been elected to something.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
