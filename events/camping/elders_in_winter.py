# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   camp_folding_chair_elders [camping/folding_chair_elders.py]: set_down_your_chair on a win (in 8 to 20 days)
# --- End of story links ---

# The Elders Meet Indoors

EVENT = {
    "id": "camp_elders_indoors",
    "stages": ["adult", "senior"],
    "after": {
        "event": "camp_folding_chair_elders",
        "option": "set_down_your_chair",
        "outcome": "win",
        "in_days": [8, 20],
    },
    "once": True,
    "title": "The Folding Chairs Come Indoors",
    "description": "A postcard in careful capitals: the Folding Chair Elders meet in a church hall out of season. They'll be in a row, watching the door. Bring your chair.",
    "options": [
        {
            "label": "Take your chair along",
            "description": "You've earned your place.",
            "critical_success": "They give you the seat by the radiator, which has not been given to anyone under ninety.",
            "success": "A mint, a nod and two hours of watching someone fail to open the hall blinds. Bliss.",
            "mild_success": "You're on the end again, by the draught.",
            "mild_failure": "You've brought the wrong chair. They look.",
            "failure": "Your chair folds up with you in it, indoors, where it echoes.",
            "critical_failure": "You scrape it across the whole floor during the silence.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "social": "-S",
            },
        },
        {
            "label": "Bake them something",
            "description": "Nobody argues with a tin.",
            "critical_success": "Your shortbread is read into the minutes as the finest since 1987.",
            "success": "The tin comes back empty, which is the whole review.",
            "mild_success": "They eat it while saying it could be shorter.",
            "mild_failure": "It's too hard for most of the row.",
            "failure": "It's the same as Old Ted's recipe. Nobody is ready.",
            "critical_failure": "You've used salt. The silence lasts until spring.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+XS",
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
        {
            "label": "Send your apologies",
            "description": "You're not sure you're ready to be that old.",
            "critical_success": "They write back that knowing when to stay in is the whole art, and promote you.",
            "success": "A quiet evening. You watch a neighbour parallel park, for practice.",
            "mild_success": "You stay in and feel a bit left out.",
            "mild_failure": "They note your absence in the minutes.",
            "failure": "They give your end of the row away.",
            "critical_failure": "They all come round, with their chairs, to see why.",
            "difficulty": "easy",
            "effects": {
                "health": "+XS",
                "stress": "-XS",
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
    ],
}
