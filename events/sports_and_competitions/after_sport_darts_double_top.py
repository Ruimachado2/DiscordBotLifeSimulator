# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   sport_darts_double_top [sports_and_competitions/darts_double_top.py]: let_gary_have_it on a win (in 2 to 8 days)
# May book:
#   then_sport_darts_double_top [sports_and_competitions/then_sport_darts_double_top.py]: ask_him_for_lessons on a win (in 2 to 8 days)
# --- End of story links ---

# Follows sport_darts_double_top, when "let_gary_have_it" went well.

EVENT = {
    "id": "after_sport_darts_double_top",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "sport_darts_double_top",
        "option": "let_gary_have_it",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Gary's New Best Friend",
    "description": "Letting Gary from the other team **win the darts final** made a lasting impression on him. He is on your doorstep asking you to be his doubles partner.",
    "options": [
        {
            "label": "Partner up",
            "description": "Gary and you. Unstoppable.",
            "critical_success": "You sweep the county doubles and split a very handsome prize.",
            "success": "A strong win and matching shirts.",
            "mild_success": "You only just win the first round and celebrate hugely.",
            "mild_failure": "Gary mutters about your elbows again.",
            "failure": "You both miss the board all evening.",
            "critical_failure": "A dart goes into the landlord's prize marrow. You have to buy the drinks and pay for the marrow.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Ask him for lessons",
            "description": "He has some skill. Sort of.",
            "critical_success": "You take to it so well that Gary weeps and calls you his finest work.",
            "success": "Your throw gets much better.",
            "mild_success": "You learn to stand properly, which is something.",
            "mild_failure": "The lesson is mostly about his childhood.",
            "failure": "He teaches you so much that you forget how to throw.",
            "critical_failure": "You put a dart through the lucky feathers on his darts and pay for new ones.",
            "effects": {"fitness": "+XS", "intelligence": "+S", "social": "+S"},
            "failure_effects": {"happiness": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Tell him you play solo",
            "description": "Gently, so he doesn't cry.",
            "critical_success": "He understands so completely that he buys you supper for your honesty.",
            "success": "He takes it well.",
            "mild_success": "He sniffs, but takes it.",
            "mild_failure": "He cries a bit.",
            "failure": "He cries a lot, in front of the pub.",
            "critical_failure": "He forms a team purely to beat you and names it after you.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
        },
    ],
}
