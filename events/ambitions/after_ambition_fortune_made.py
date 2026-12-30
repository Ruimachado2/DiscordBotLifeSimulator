# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   ambition_fortune_made [ambitions/fulfilled_fortune.py]: buy_the_scouts_a_minibus on a win (in 2 to 8 days)
# --- End of story links ---

# Follows ambition_fortune_made, when "buy_the_scouts_a_minibus" went well.

EVENT = {
    "id": "after_ambition_fortune_made",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "ambition_fortune_made",
        "option": "buy_the_scouts_a_minibus",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "conditions": {"flags": ["fulfilled_fortune"]},
    "title": "The Scouts Want a Driver",
    "description": "The minibus you bought the scouts is the talk of the town, and they love it. Today the scout leader turns up to ask whether you'd do them the honour of **coming on the first camp**.",
    "options": [
        {
            "label": "Go camping",
            "description": "Sausages, songs and one damp sleeping bag.",
            "critical_success": "You light the fire first go and are made an honorary scout, with a badge the size of a saucer.",
            "success": "A splendid weekend. You sing things you thought you'd forgotten.",
            "mild_success": "Nice company, hard ground.",
            "mild_failure": "You share a tent with the champion snorer of the troop.",
            "failure": "It rains sideways and your boots float away.",
            "critical_failure": "You put the tent up on an ants' nest, then the tent catches the breeze with you in it.",
            "effects": {"happiness": "+L", "fitness": "+S"},
            "failure_effects": {"stress": "+M", "health": "-S"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Teach them something",
            "description": "Pass on what you know.",
            "critical_success": "Your lesson is so good that parents queue to thank you, and three scouts want to be you.",
            "success": "They learn a useful thing and one very good knot.",
            "mild_success": "They listen for nearly four minutes.",
            "mild_failure": "A nine-year-old corrects you.",
            "failure": "You tie yourself to the minibus.",
            "critical_failure": "They take your advice on campfires too far.",
            "effects": {"intelligence": "+S", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "standing": {"success": {"neighbours": "+1"}},
        },
        {
            "label": "Send a hamper instead",
            "description": "All the joy, none of the mud.",
            "critical_success": "The hamper is so well received that they name a knot after you, and send home a tin of the best flapjack.",
            "success": "They're delighted, and you sleep in a real bed.",
            "mild_success": "It goes down well, apart from the olives.",
            "mild_failure": "A seagull gets there first.",
            "failure": "It's opened on the bus and the bus now smells of cheese for ever.",
            "critical_failure": "You sent your own washing by mistake.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "conduct": "kind",
        },
    ],
}
