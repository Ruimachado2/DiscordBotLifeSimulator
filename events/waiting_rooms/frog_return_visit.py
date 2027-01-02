# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   wait_frog_invitation [waiting_rooms/frog_invitation.py]: go_and_take_something on a win (in 5 to 14 days)
# --- End of story links ---

# The Return Visit

EVENT = {
    "id": "wait_frog_return_visit",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "once": True,
    "title": "The Return Visit",
    "after": {
        "event": "wait_frog_invitation",
        "option": "go_and_take_something",
        "outcome": "win",
        "in_days": [5, 14],
    },
    "description": "The frog from the surgery had you to tea at the pond, so it thinks it's only polite to visit you too. It is on your doormat in a small hat, with two relatives.",
    "options": [
        {
            "label": "Run them a bath to sit in",
            "description": "A good host thinks ahead.",
            "critical_success": "They declare it the finest sitting room in the county. The pond will speak of you for years.",
            "success": "A splendid, splashy afternoon.",
            "mild_success": "They're happy, though they find the water a bit cold.",
            "mild_failure": "You've left the bubbles in.",
            "failure": "It was the hot tap. There is a great deal of fuss.",
            "critical_failure": "The bath overflows and the frogs cheer as it comes through the ceiling.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "sets": {
                "rep": {
                    "frogs": "+2",
                },
            },
            "failure_sets": {
                "rep": {
                    "frogs": "-1",
                },
            },
        },
        {
            "label": "Serve your best biscuits",
            "text_variants": [
                {
                    "conditions": {
                        "flags": ["pet_toaster"],
                        "pets": {"min": 1},
                    },
                    "success": "Crumbles makes little strips of toast as well. Both plates are cleared and the guests say kind things.",
                    "failure": "You only have the plain ones, and Crumbles refuses to make toast for guests.",
                }
            ],
            "description": "They liked your taste.",
            "critical_success": "The eldest relative eats one, weeps and leaves you something shiny from the bottom of the pond.",
            "success": "The plate is cleared and compliments are paid.",
            "mild_success": "They suck the icing off and put the rest back.",
            "mild_failure": "The biscuits go soft in their hands and they blame the biscuits.",
            "failure": "You only have the plain ones.",
            "critical_failure": "One gets stuck in a relative, and you're all back at the surgery.",
            "effects": {
                "social": "+S",
            },
            "failure_effects": {
                "social": "-S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "sets": {
                "rep": {
                    "frogs": "+1",
                },
            },
        },
        {
            "label": "Hide behind the sofa",
            "description": "You're not dressed.",
            "critical_success": "They think you're doing a serious tradition and join you.",
            "success": "They leave a polite lily leaf and hop off.",
            "mild_success": "They wait ten minutes, then go.",
            "mild_failure": "They can see your feet.",
            "failure": "They let themselves in through the cat flap.",
            "critical_failure": "They settle down to wait until you come home, and you're home.",
            "effects": {
                "stress": "-S",
            },
            "failure_sets": {
                "rep": {
                    "frogs": "-1",
                },
            },
            "difficulty": "easy",
        },
    ],
}
