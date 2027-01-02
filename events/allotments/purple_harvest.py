# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   allot_mystery_seeds [allotments/mystery_seeds.py]: plant_them_anyway on a win (in 4 to 9 days)
# --- End of story links ---

# What the Plain Packet Grew

EVENT = {
    "id": "allot_purple_harvest",
    "title": "What the Plain Packet Grew",
    "after": {
        "event": "allot_mystery_seeds",
        "option": "plant_them_anyway",
        "outcome": "win",
        "in_days": [4, 9],
    },
    "once": True,
    "description": "The seeds you planted on a Tuesday have been busy. A purple pod the length of your arm is hanging over the allotment gate, and it seems to be meant for you. It is ticking.",
    "options": [
        {
            "label": "Open it",
            "description": "Gently. With a butter knife.",
            "critical_success": "Inside are purple beans, a second hat and a seed packet that says 'Well done'.",
            "success": "Fat purple beans that taste of birthday cake.",
            "mild_success": "Three beans and a warm smell.",
            "mild_failure": "It sighs and stays shut.",
            "failure": "It opens all at once and covers you in purple fluff.",
            "critical_failure": "The ticking was hiccups. They are catching.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Take it to the show",
            "description": "Let the judges worry about it.",
            "critical_success": "It takes a cup made specially for it, with a cheque inside.",
            "success": "Highly commended in a class nobody can name.",
            "mild_success": "All the judges can say is that it is definitely there.",
            "mild_failure": "It will not fit through the flap of the tent.",
            "failure": "The judges disqualify it for ticking.",
            "critical_failure": "It gets loose among the sponge cakes.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Wait for a Wednesday",
            "description": "The seed packet said some days are better than others.",
            "critical_success": "On Wednesday it opens politely and hands you exactly what you fancied for tea.",
            "success": "On Wednesday it ripens without any trouble at all.",
            "mild_success": "It waits with you.",
            "mild_failure": "Wednesday comes and it has moved to the gatepost.",
            "failure": "On Wednesday it explodes, and then it goes rotten.",
            "critical_failure": "Every gate in the street now has a pod.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
        },
    ],
}
