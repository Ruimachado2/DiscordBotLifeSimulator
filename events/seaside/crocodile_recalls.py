# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sea_puppet_show [seaside/puppet_show.py]: side_with_the_crocodile on a win (in 4 to 10 days)
# --- End of story links ---

# The Crocodile Needs a Judge

EVENT = {
    "id": "sea_crocodile_recalls",
    "title": "The Crocodile Needs a Judge",
    "after": {
        "event": "sea_puppet_show",
        "option": "side_with_the_crocodile",
        "outcome": "win",
        "in_days": [4, 10],
    },
    "once": True,
    "description": "A striped puppet booth has been set up outside your door. The curtain opens. 'You were fair about the sausages,' says the crocodile. 'Now there's the matter of the custard.'",
    "options": [
        {
            "label": "Hear both sides",
            "description": "Sit on the step like a judge.",
            "critical_success": "Your judgment on custard is so wise that the whole street applauds and fills your lap with coins.",
            "success": "Both sides accept the ruling and take a bow.",
            "mild_success": "The custard is shared out. Nobody is thrilled.",
            "mild_failure": "The policeman puppet will not stop interrupting.",
            "failure": "You are hit with a very small stick.",
            "critical_failure": "Both puppets turn on you for a whole second act.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "intelligence": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Side with him again",
            "description": "Loyalty counts.",
            "critical_success": "He is so touched that he names you Lord Chief Sausage and pays your fee in full.",
            "success": "He kisses your hand, or bites it gently.",
            "mild_success": "You win the point and lose the neighbours.",
            "mild_failure": "It turns out he is obviously in the wrong this time.",
            "failure": "The custard goes all over you.",
            "critical_failure": "He changes sides mid-ruling and leaves you to it.",
            "effects": {"happiness": "+M"},
            "money_gained": {"critical_success": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Say court is closed",
            "description": "It is nearly teatime.",
            "critical_success": "The curtain falls at once. You find a packet of sausages on the step.",
            "success": "The booth packs itself up.",
            "mild_success": "They agree to stop for now and carry on next summer.",
            "mild_failure": "The crocodile peeps out to see if you meant it.",
            "failure": "They stay all evening, arguing quietly.",
            "critical_failure": "They hold the trial anyway, and you are the accused.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
        },
    ],
}
