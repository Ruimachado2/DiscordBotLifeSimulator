# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pet_hedgehog_hotel [pets_and_animals/hedgehog_hotel.py]: build_them_a_proper_hotel on a win (in 6 to 16 days)
# --- End of story links ---

# Follows building the hedgehogs a hotel.

EVENT = {
    "id": "pet_hedgehog_lodgers",
    "stages": ["teen", "young_adult", "adult"],
    "once": True,
    "title": "A Word from the Management",
    "after": {
        "event": "pet_hedgehog_hotel",
        "option": "build_them_a_proper_hotel",
        "outcome": "win",
        "in_days": [6, 16],
    },
    "description": "A leaf has been pushed under the back door. The hotel you built for the hedgehogs is now fully booked until spring, and the oldest hedgehog is waiting on the step. He would like to talk about making it bigger, and maybe what he can do for you.",
    "options": [
        {
            "label": "Build the extension",
            "description": "Room for two more and a lobby.",
            "critical_success": "The new part opens to lots of happy snuffling. A wildlife TV show films it and pays you.",
            "success": "A handsome extension. You are given the best leaf.",
            "mild_success": "It leans, but they like a lean.",
            "mild_failure": "You build it facing the wrong way. They discuss it at length.",
            "failure": "The roof comes down on the breakfast area.",
            "critical_failure": "You extend into the compost heap, which already had a tenant.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+L", "money": "-XS"},
            "money_gained": {"critical_success": "+S"},
            "sets": {"flags": ["hedgehog_friends"]},
        },
        {
            "label": "Ask for help with the slugs",
            "description": "A fair exchange.",
            "critical_success": "Forty hedgehogs clear the garden overnight. Your lettuces have never looked so pleased with themselves.",
            "success": "The night shift arrives. By morning, not a slug in sight.",
            "mild_success": "They eat a few slugs and then want to talk about it.",
            "mild_failure": "They're full. Try again on Tuesday.",
            "failure": "They invite the slugs in as guests.",
            "critical_failure": "An argument about extra pay ends with a hedgehog in your boot.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "sets": {"flags": ["hedgehog_friends"]},
        },
        {
            "label": "Hand over the management",
            "description": "It's their hotel now.",
            "critical_success": "He accepts with dignity and leaves you a tiny brass key. You may call in whenever you like.",
            "success": "He runs it beautifully. All you do is admire it.",
            "mild_success": "He takes over, and changes the sign to something in hedgehog.",
            "mild_failure": "He wants you to stay on as cleaner.",
            "failure": "He takes this as an insult to his retirement plans.",
            "critical_failure": "The hotel is sold to a fox.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
        },
    ],
}
