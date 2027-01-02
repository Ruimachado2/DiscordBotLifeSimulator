# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_museum_sit_for_portrait [museum/after_museum_sit_for_portrait.py]: ask_for_a_small_one on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# A way in to being a portrait: a painter who puts a lot of the sitter in.

EVENT = {
    "id": "museum_sit_for_portrait",
    "title": "A Very Good Likeness",
    "conditions": {"form": "human"},
    "weight": 1.9,
    "description": "The town museum has a visiting painter, and she would like to paint a picture of you. She is famous for putting a lot of the real person into her paintings.\n\n'Hardly any of them complain,' she says, mixing a paint that is exactly the colour of your ears.",
    "options": [
        {
            "label": "Let her paint you",
            "key": "sit_for_her",
            "description": "Chin up. Look at the vase.",
            "critical_success": "It's so like you that the attendant says good night to it. You walk home feeling well worth painting.",
            "success": "It's a lovely picture. You keep all of yourself, and she keeps the sketch.",
            "mild_success": "She's caught your eyes, and gives them back at the end.",
            "mild_failure": "She says 'nearly', and steps back, and so does the whole room. You're in the frame.",
            "failure": "You feel a brush go past your nose from the inside. You're a painting, and it's a good one.",
            "critical_failure": "She adds the last dot, and you're looking out at an empty chair. It's your chair. You're the portrait.",
            "checks": {"health": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "failure_sets": {"form": "portrait"},
        },
        {
            "label": "Look at her other work first",
            "description": "They do have very lively eyes.",
            "critical_success": "You work out the trick of it and ask her outright. She's so impressed that she gives you a lesson, in chalk, which is safer.",
            "success": "You spot that every sitter is holding a door handle. You make your excuses.",
            "mild_success": "You decide to be busy that day. She's very understanding.",
            "mild_failure": "They all look slightly to the left, where the door is.",
            "failure": "One of them sneezes. The painter says it's the varnish.",
            "critical_failure": "One of them mouths 'RUN'. You're so busy trying to read its lips that you knock over the turps.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "stress": "-S"},
            "failure_effects": {"stress": 20},
            "difficulty": "easy",
        },
        {
            "label": "Ask for a small one",
            "description": "Head and shoulders. Less of you to put in.",
            "critical_success": "She paints only your good side, and it seems to rub off on the other one.",
            "success": "It's sweet. It goes in the gift shop and people buy you as a magnet.",
            "mild_success": "It's the size of a stamp. You're a bit tired afterwards, but you're all there.",
            "mild_failure": "She stops at the neck, and you can't feel anything below it for a week.",
            "failure": "She gets carried away and does you full length. You're in it, boots and all.",
            "critical_failure": "She starts with the head. It's enough. You're a small portrait.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "high_failure_sets": {"form": "portrait"},
            "critical_failure_sets": {"form": "portrait"},
        },
    ],
}
