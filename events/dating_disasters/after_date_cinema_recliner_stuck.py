# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   date_cinema_recliner_stuck [dating_disasters/cinema_recliner_stuck.py]: ask_the_woman_behind_to_swap on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows date_cinema_recliner_stuck, when "ask_the_woman_behind_to_swap" went badly.

EVENT = {
    "id": "after_date_cinema_recliner_stuck",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "date_cinema_recliner_stuck",
        "option": "ask_the_woman_behind_to_swap",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {"partner": "single"},
    "title": "Row F Remembers",
    "description": "Asking the woman behind you to swap seats went very badly. Now you're in the post office queue and **there she is, right behind you**, breathing in to say something.",
    "options": [
        {
            "label": "Apologise first",
            "description": "Get in before she does.",
            "critical_success": "She's so disarmed that she apologises back, and slips you two tickets and a note from her purse.",
            "success": "She sniffs, then nods. Peace in the post office.",
            "mild_success": "She accepts, on condition that you switch your phone off for ever.",
            "mild_failure": "She says 'shh'.",
            "failure": "She tells the whole queue the story from the start.",
            "critical_failure": "Your apology is so loud that the clerk asks you to leave.",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Let her go first",
            "description": "Give her the place, say nothing.",
            "critical_success": "She buys the winning scratch card, decides you're lucky and splits it with you.",
            "success": "She takes it as her due. Honour is satisfied.",
            "mild_success": "She takes the place and nineteen minutes.",
            "mild_failure": "Her friend slips in too.",
            "failure": "You let through an entire coach trip.",
            "critical_failure": "The post office shuts just as you reach the front, and your parcel fine is due.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Shush her",
            "description": "Revenge is a dish served in a queue.",
            "critical_success": "It's perfectly timed. The whole post office applauds, and she herself admits it was good.",
            "success": "She closes her mouth. You've never felt so powerful.",
            "mild_success": "She shushes your shush.",
            "mild_failure": "You shush so hard that you spit.",
            "failure": "She has her handbag with her.",
            "critical_failure": "She turns out to be the clerk's landlady, and your stamps now cost double.",
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": "+M", "health": "-S"},
            "conduct": "selfish",
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
