# --- Story links (written by writer_tools.story_links: don't edit) ---
# Always books:
#   town_dot_wedding [townsfolk/dot_postcard.py]: any option (in 10 to 25 days)
# --- End of story links ---

# Auntie Dot: an honorary aunt, never real family.

EVENT = {
    "id": "town_dot_arrives",
    "once": True,
    "weight": 12,
    "title": "Auntie Dot",
    "description": "A woman with three suitcases and a ferret says she's your **Auntie Dot**. She isn't your aunt. She came to one christening, and she's been meaning to pop back.",
    "options": [
        {
            "label": "Let her stay the week",
            "description": "Just the week.",
            "critical_success": "She cooks, mends things and, as she leaves, makes you take a fat envelope. 'For the christening,' she says.",
            "success": "The week is chaos and you've never laughed so much.",
            "mild_success": "She stays ten days.",
            "mild_failure": "The ferret moves into your shoe.",
            "failure": "She rearranges everything, including your post.",
            "critical_failure": "The ferret eats something irreplaceable and she blames your housekeeping.",
            "conduct": "kind",
            "money_gained": {"critical_success": "+L"},
            "money_lost": {"critical_failure": "-M"},
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Point out she isn't your aunt",
            "description": "Gently.",
            "critical_success": "She agrees, gives you a tenner for honesty and calls herself your aunt anyway.",
            "success": "She says that's a technicality, and leaves a cake.",
            "mild_success": "She says 'Not with that attitude,' and leaves.",
            "mild_failure": "She cries on the step.",
            "failure": "She tells the street you turned family away.",
            "critical_failure": "She stays on the doorstep for two nights, with the ferret.",
            "conduct": "honest",
            "money_gained": {"critical_success": "+S"},
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Send her next door",
            "description": "They have a spare room.",
            "critical_success": "Next door adore her and bring you a hamper for the introduction.",
            "success": "She takes to them.",
            "mild_success": "She takes to them for an afternoon.",
            "mild_failure": "She's back by six.",
            "failure": "Next door post the ferret back.",
            "critical_failure": "Next door now believe you're related to her, and send the bill.",
            "standing": {
                "critical_success": {"neighbours": "+2"},
                "critical_failure": {"neighbours": "-2"},
            },
            "money_lost": {"critical_failure": "-S"},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
