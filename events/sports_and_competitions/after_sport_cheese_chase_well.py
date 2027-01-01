# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sport_cheese_chase [sports_and_competitions/cheese_chase.py]: roll_down_like_a_log on a win (in 2 to 8 days)
# --- End of story links ---

# Follows sport_cheese_chase, when "roll_down_like_a_log" went well.

EVENT = {
    "id": "after_sport_cheese_chase_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "sport_cheese_chase",
        "option": "roll_down_like_a_log",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Lower Wobbling Wants a Coach",
    "description": "Your prize-winning roll down the hill after the cheese has not been forgotten. Lower Wobbling's juniors have written, in crayon, asking you to **teach them to roll**.\n\nThey have a slope, a small cheese and no fear.",
    "options": [
        {
            "label": "Coach them properly",
            "description": "Arms in, chin tucked, whistle.",
            "critical_success": "Your squad rolls in perfect formation, and the village presents you with a cheese of your own.",
            "success": "They're rolling straight by teatime. Their parents adore you.",
            "mild_success": "Most of them roll. One walks, with dignity.",
            "mild_failure": "They roll in every direction, and you spend the day fetching.",
            "failure": "You demonstrate, hit a gatepost and coach the rest from a bench.",
            "critical_failure": "The whole squad rolls through the vicarage garden party.",
            "effects": {"fitness": "+S", "social": "+M"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
            "conduct": "kind",
            "critical_failure_effects": {"social": -30},
        },
        {
            "label": "Show off instead",
            "description": "One more legendary roll.",
            "critical_success": "You go so fast that the church bell rings as you pass. A passing photographer pays for the picture.",
            "success": "Another flawless descent. The children gasp.",
            "mild_success": "A decent roll with a wobble in the middle.",
            "mild_failure": "You roll into a cowpat, which the children will treasure for ever.",
            "failure": "You're dizzy until Sunday.",
            "critical_failure": "You miss the bottom altogether and carry on into the next field, then the river.",
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"health": "-M", "happiness": "-S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Charge for lessons",
            "description": "Genius has a price.",
            "critical_success": "Grown-ups turn up too, all paying cheerfully. You've founded an academy.",
            "success": "A decent little earner for one afternoon.",
            "mild_success": "You're paid partly in coins and partly in cheese rind.",
            "mild_failure": "Two children pay, and one wants it back.",
            "failure": "The village thinks it's a bit much and tells you so.",
            "critical_failure": "A pupil's glasses are broken on the way down, and you're handed the bill.",
            "effects": {"money": "+M"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "conduct": "selfish",
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
