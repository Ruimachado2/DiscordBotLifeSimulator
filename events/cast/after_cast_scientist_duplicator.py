# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_scientist_duplicator [cast/scientist_duplicator.py]: share_the_chores on a win (in 2 to 8 days)
# --- End of story links ---

# Follows cast_scientist_duplicator, when "share_the_chores" went well.

EVENT = {
    "id": "after_cast_scientist_duplicator",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "cast_scientist_duplicator",
        "option": "share_the_chores",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {"cast": {"scientist": "met"}},
    "title": "What Did the Other You Do?",
    "description": "The copy of you from Doctor Sprocket's machine helped with the chores and then faded. It seems it was busy in other ways too: **people keep thanking you** for things you never did.",
    "options": [
        {
            "label": "Accept the thanks",
            "description": "Smile and nod.",
            "critical_success": "It turns out the other you was owed money, and it's yours. So are the compliments.",
            "success": "You bask in it. It's a very pleasant week.",
            "mild_success": "You accept a cake for something involving a ladder.",
            "mild_failure": "Someone asks you to do it again. You've no idea what.",
            "failure": "The other you also promised to help somebody move on Saturday.",
            "critical_failure": "The other you joined a choir, and they're expecting a solo.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Come clean",
            "description": "It was a different you.",
            "critical_success": "They're so impressed by your honesty, and by the whole business of the copy, that people buy you lunch all week.",
            "success": "They take it in their stride. This is that sort of town.",
            "mild_success": "Some believe you. Some think you're being modest.",
            "mild_failure": "They feel cheated and want the thanks back.",
            "failure": "They think you're ashamed of being nice.",
            "critical_failure": "Doctor Sprocket hears, and offers to make four more.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
        },
        {
            "label": "Live up to it",
            "description": "Be as good as your copy.",
            "critical_success": "You outdo yourself entirely. The town says you've never been better, and you half believe it.",
            "success": "You do a few good turns and find that you like it.",
            "mild_success": "You manage one good turn and need a sit down.",
            "mild_failure": "Your double was far fitter than you.",
            "failure": "You help the wrong person with the wrong thing.",
            "critical_failure": "You put your back out trying to lift what the other you lifted.",
            "effects": {"social": "+M", "fitness": "+S"},
            "failure_effects": {"stress": "+S", "health": -15},
            "checks": {"fitness": 1},
            "conduct": "kind",
        },
    ],
}
