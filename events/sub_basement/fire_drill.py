# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   basement_fire_drill [sub_basement/fire_drill.py]: any option on a loss (in 2 days)
# May book:
#   basement_fire_drill [sub_basement/fire_drill.py]: any option on a loss (in 2 days), if its conditions hold
# --- End of story links ---

# The safety net: a way out for anyone still short of a stamp after a week.

EVENT = {
    "id": "basement_fire_drill",
    "title": "This Is Not a Drill (It Is a Drill)",
    "place": "sub_basement",
    "weight": 8,
    "conditions": {"days_away": {"min": 6}},
    "faction": None,
    "description": "A bell's ringing. All down the endless corridor, clerks are putting on their coats, the most important ones first. A door you'd taken for a wall is standing open. Behind it are stairs, and they go up.\n\n'Assembly point's the car park,' says someone with a whistle. 'No forms required.' He sounds shocked.",
    "options": [
        {
            "label": "Walk, don't run",
            "description": "Join the line. Look as if you've a pension.",
            "critical_success": "You fall in between two clerks and discuss the weather nobody's seen. In the car park, you just keep walking. Home.",
            "success": "Up you go, nine floors, and out into the rain. It's beautiful rain. You're home.",
            "mild_success": "You're counted twice, and you come out as one and a half, but you come out. Home.",
            "mild_failure": "You're asked for your grade. You say 'lemon'. The door closes.",
            "failure": "The line goes in order of how important your job is. By the time it gets to you, the drill's over.",
            "critical_failure": "They make you fire warden. The fire warden goes last. The fire warden also goes back in.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "sets": {
                "place": "home",
                "flags": ["left_sub_basement", "-stamp_green", "-stamp_moss", "-stamp_invisible"],
            },
            "failure_followup": {"event": "basement_fire_drill", "in_days": 2},
        },
        {
            "label": "Run",
            "description": "Nine floors. Two steps at a time.",
            "critical_success": "You burst out into daylight with your arms up, and a man washing his car gives you a round of applause. Home.",
            "success": "Your legs give up by the fourth floor, but you don't. You're out, and home.",
            "mild_success": "You're overtaken by the woman with the trolley, but you're out. Home.",
            "mild_failure": "There's no running. There's a form about running.",
            "failure": "You run up nine floors of a staircase that's only got eight.",
            "critical_failure": "You run into the man with the whistle. He swallows it. He's sent for a stamp to have it removed, and you're to hold his hat.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "sets": {
                "place": "home",
                "flags": ["left_sub_basement", "-stamp_green", "-stamp_moss", "-stamp_invisible"],
            },
            "failure_followup": {"event": "basement_fire_drill", "in_days": 2},
        },
        {
            "label": "Help the old clerk with his coat",
            "description": "He's been trying to find the other sleeve since the bell.",
            "critical_success": "You find the sleeve. He takes your arm, and they hold the door for the pair of you. At the top he looks at the sky and says 'bigger'. You're home.",
            "success": "You get him buttoned and up all nine floors, one at a time. You say goodbye by the bins. Home.",
            "mild_success": "You both get into the same coat, but it goes up the stairs all right. Home.",
            "mild_failure": "There isn't another sleeve. It's a tablecloth.",
            "failure": "By the time you've got him into it, the bell has stopped, and he'd like to take it off.",
            "critical_failure": "He's cold, he's cross and he's Head of Sub-Basement 9. He sits you down for a serious talk about sleeves.",
            "conduct": "kind",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {
                "place": "home",
                "flags": ["left_sub_basement", "-stamp_green", "-stamp_moss", "-stamp_invisible"],
            },
            "failure_followup": {"event": "basement_fire_drill", "in_days": 2},
        },
    ],
}
