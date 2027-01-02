# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   dare_cliff_ironing [daredevils/cliff_ironing.py]: iron_the_club_s_shirts_on_the_picnic_blanket on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows dare_cliff_ironing, when "iron_the_club_s_shirts_on_the_picnic_blanket" went badly.

EVENT = {
    "id": "after_dare_cliff_ironing",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "dare_cliff_ironing",
        "option": "iron_the_club_s_shirts_on_the_picnic_blanket",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "A Matter of Creases",
    "description": "Your ironing on the picnic blanket did not impress the extreme ironing club. A shirt has arrived in the post, very badly creased, with a note: **'Redeem yourself. Anywhere but a blanket.'**",
    "options": [
        {
            "label": "Iron on a moving bus",
            "description": "Top deck, round the corners.",
            "critical_success": "Not one crease, through two roundabouts. The club takes you back with honours and the passengers collect money for you.",
            "success": "A crisp shirt and a round of applause from the back seat.",
            "mild_success": "One good sleeve before your stop.",
            "mild_failure": "The bus stops suddenly and you look very silly.",
            "failure": "The driver makes you get off at the sewage works.",
            "critical_failure": "You scorch a seat and the bus company sends the bill.",
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+M", "health": "-S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Iron up a tree",
            "description": "Height without the sea.",
            "critical_success": "You finish the shirt on the highest branch, with a bird holding the collar. It's legendary.",
            "success": "A fine shirt, pressed among the leaves.",
            "mild_success": "You come down with most of the shirt.",
            "mild_failure": "The extension lead won't reach.",
            "failure": "You're stuck until the shirt is used as a flag.",
            "critical_failure": "The branch goes, and so do you, iron first.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-M", "stress": "+S"},
            "checks": {"health": 1},
        },
        {
            "label": "Post it back pressed",
            "description": "Done at home. Say nothing.",
            "critical_success": "It's so perfect that they assume you did it on a lighthouse, and send you a prize cheque.",
            "success": "They accept it and ask no questions.",
            "mild_success": "They think you used a table.",
            "mild_failure": "They find a biscuit crumb in the collar, and you're found out.",
            "failure": "It's creased again by the time it arrives.",
            "critical_failure": "You iron the note into the shirt, reading backwards: 'I did this on the sofa'.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
