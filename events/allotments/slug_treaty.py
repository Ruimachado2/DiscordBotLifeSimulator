# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   allot_slug_delegation [allotments/slug_delegation.py]: negotiate_a_treaty on a win (in 3 to 8 days)
# --- End of story links ---

# The Slugs Honour the Treaty

EVENT = {
    "id": "allot_slug_treaty",
    "title": "The Slugs Honour the Treaty",
    "after": {
        "event": "allot_slug_delegation",
        "option": "negotiate_a_treaty",
        "outcome": "win",
        "in_days": [3, 8],
    },
    "once": True,
    "description": "A trail of slime on your front step spells out HELP. The snails have marched on the lettuces, and the slugs you made a treaty with are calling on their ally.",
    "options": [
        {
            "label": "March out beside them",
            "description": "You made a promise.",
            "critical_success": "The snails see you coming and surrender on the spot. The slugs carry a lettuce leaf home for you, like a medal.",
            "success": "Together you see the snails off. The lead slug bows, which takes some time.",
            "mild_success": "You hold one side of the plot. The slugs hold the other, mostly.",
            "mild_failure": "You arrive late and in slippers. The slugs are polite about it.",
            "failure": "The snails win the lettuces and the slugs blame your footwork.",
            "critical_failure": "You tread in something. Both armies stop to watch you hop home.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Send a crate of lettuce",
            "description": "Support from a safe distance.",
            "critical_success": "Your crate is so fine that both armies sit down to lunch and end the war.",
            "success": "The slugs are fed, cheered and victorious.",
            "mild_success": "It arrives slightly wilted and is gratefully eaten anyway.",
            "mild_failure": "The snails intercept the crate.",
            "failure": "You send it to the wrong plot, where a stranger thanks you warmly.",
            "critical_failure": "The crate is opened to find it was mostly cress. The slugs remember cress.",
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Say you were never at war",
            "description": "Check the tiny words in the treaty.",
            "critical_success": "You find a rule so clever that the slugs apologise for bothering you.",
            "success": "The rule works. The slugs slide off to manage on their own.",
            "mild_success": "They accept, with a long, damp look.",
            "mild_failure": "The tiny words turn out to be written in slime, and they have smudged.",
            "failure": "They declare the treaty over and you find them in your shoes.",
            "critical_failure": "Slugs in the shoes, the kettle and the post. It is a long week.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "critical_failure_effects": {"happiness": -30},
        },
    ],
}
