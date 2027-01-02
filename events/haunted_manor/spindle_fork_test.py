# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   manor_last_night [haunted_manor/last_night.py]: offer_spindle_a_job_for_the_afterlife on a win (in 3 to 10 days)
# --- End of story links ---

# Spindle's lessons, for the new owner who kept him on.

EVENT = {
    "id": "manor_fork_lesson",
    "title": "The Forks",
    "description": "Spindle can work with a microwave in the house. He can't work for someone who doesn't know the forks. He has laid all eleven out on the long table at Mallowmere, put on his best see-through waistcoat and cleared his throat. 'We begin,' he says, 'with the one for regret.'",
    "once": True,
    "after": {
        "event": "manor_last_night",
        "option": "offer_spindle_a_job_for_the_afterlife",
        "outcome": "win",
        "in_days": [3, 10],
    },
    "options": [
        {
            "label": "Study them properly",
            "description": "Take notes.",
            "critical_success": "All eleven, first time. Spindle turns quite solid with pride for almost a minute.",
            "success": "You get ten. He says the eleventh was too hard even for a lord.",
            "mild_success": "You get the big ones. He calls it a beginning.",
            "mild_failure": "You mix up fish and regret. So does he, secretly.",
            "failure": "You use the pickle fork on soup. He has to lie down, above the table.",
            "critical_failure": "You drop the lot down the back of the dresser, where they've started to breed.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
                "stress": "-M",
            },
        },
        {
            "label": "Throw a dinner party",
            "description": "Learn on the job.",
            "critical_success": "The dinner is the talk of the county. Spindle serves, floating, and nobody minds at all.",
            "success": "Your guests are charmed. Only one faints when the gravy pours itself.",
            "mild_success": "Good food, a few funny looks at the butler.",
            "mild_failure": "Spindle corrects your guests' elbows until they leave early.",
            "failure": "The soup arrives through the vicar.",
            "critical_failure": "Spindle quits halfway through pudding, then changes his mind, noisily, all night.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+L",
                "money": "-S",
            },
        },
        {
            "label": "Ask for his life story instead",
            "description": "He's clearly dying to tell it. Again.",
            "critical_success": "He talks until dawn and tells you where Hester hid her tin of pound notes.",
            "success": "A fine evening by the fire with two hundred years of gossip.",
            "mild_success": "You doze off somewhere around 1850. He doesn't notice.",
            "mild_failure": "It's mostly about silver polish.",
            "failure": "He realises you're dodging the forks.",
            "critical_failure": "He gets to the sacking again and every window in the house slams.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
            },
        },
        {
            "label": "Use your fingers",
            "description": "It all goes to the same place.",
            "critical_success": "Spindle is appalled, then curious, then eats a ghostly chip with his fingers for the first time since 1801 and weeps with joy.",
            "success": "He looks away politely and pretends it didn't happen.",
            "mild_success": "He serves the next course in a bucket, to make a point.",
            "mild_failure": "He puts gloves on your hands as you sleep.",
            "failure": "He hides all the food until you behave.",
            "critical_failure": "The portraits tut. All night. In unison.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+S",
                "stress": "-M",
            },
        },
    ],
}
