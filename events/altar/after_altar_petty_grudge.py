# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   altar_petty_grudge [altar/altar_petty_grudge.py]: ignore_it_all on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows altar_petty_grudge, when "ignore_it_all" went badly.

EVENT = {
    "id": "after_altar_petty_grudge",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "altar_petty_grudge",
        "option": "ignore_it_all",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Woods Want More",
    "description": "You lost your temper, and Grizelda enjoyed it enormously. She liked it so much that a note in mossy letters has arrived: **'Do that again. Wednesday.'** Your laces are already twitching.",
    "options": [
        {
            "label": "Refuse to give her a show",
            "description": "Slip-on shoes and a fixed smile.",
            "critical_success": "Your smile doesn't move all Wednesday. The woods go very quiet, and then a little acorn of respect drops at your feet.",
            "success": "You get through Wednesday calmly. Nothing to see here.",
            "mild_success": "You only swear once, and under your breath.",
            "mild_failure": "Your slip-ons slip off.",
            "failure": "Your smile breaks at teatime, and so does the teapot.",
            "critical_failure": "You shout at a traffic light in front of the school trip.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"health": 1},
        },
        {
            "label": "Take her a biscuit",
            "description": "A small apology for a small goddess.",
            "critical_success": "She takes the biscuit and, after a long think, gives your shoelaces a double knot for life.",
            "success": "The note crumbles to leaves. Your tea stays warm.",
            "mild_success": "She takes it, and only one lace stays undone.",
            "mild_failure": "It was the wrong biscuit.",
            "failure": "She says a shop-bought one is worse than none.",
            "critical_failure": "A squirrel gets it first, and she blames you.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
        },
        {
            "label": "Stage a better tantrum",
            "description": "If she wants a show, rehearse one.",
            "critical_success": "It's such a magnificent tantrum that passers-by throw coins, and even the woods applaud.",
            "success": "You give it your all and feel wonderfully calm afterwards.",
            "mild_success": "A good stamp of the foot, but a weak ending.",
            "mild_failure": "You pull something in your neck.",
            "failure": "Your neighbour thinks it's aimed at them.",
            "critical_failure": "You stamp on a rake.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S", "health": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
