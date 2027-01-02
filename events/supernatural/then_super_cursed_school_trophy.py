# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_super_cursed_school_trophy [supernatural/after_super_cursed_school_trophy.py]: put_the_key_back_quietly on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_super_cursed_school_trophy, when "put_the_key_back_quietly" went well.

EVENT = {
    "id": "then_super_cursed_school_trophy",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_super_cursed_school_trophy",
        "option": "put_the_key_back_quietly",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
    ],
    "title": "Match Day",
    "description": "**The cabinet key is safely back where it belongs.** But the school netball team has its biggest match in years coming, and the old cup has begun to glow hopefully whenever you walk past.",
    "options": [
        {
            "label": "Take the cup to the match",
            "description": "With permission, this time",
            "critical_success": "It glows from the first whistle and the team wins by a mile. You're carried out on shoulders.",
            "success": "The cup watches from a chair and seems deeply content.",
            "mild_success": "They draw, and the cup flickers politely.",
            "mild_failure": "The cup dims at every missed shot, pointedly.",
            "failure": "You're told trophies don't attend matches.",
            "critical_failure": "The cup flares so brightly that both teams stop to shield their eyes, and it's your fault.",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
        },
        {
            "label": "Tell the team about it",
            "description": "They could use the history",
            "critical_success": "The captain promises the cup a win in its honour, and delivers. You're made official team historian.",
            "success": "They give it a respectful pat before the game.",
            "mild_success": "A few listen. It glows for those ones.",
            "mild_failure": "They think you're trying to put them off.",
            "failure": "Someone laughs, and the cup goes out.",
            "critical_failure": "Half the team refuses to play near it and you're asked to explain yourself.",
            "effects": {"social": "+S", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
        },
        {
            "label": "Walk the long way round",
            "description": "Keep away from the cup",
            "critical_success": "You find a quiet corridor with a sunny window seat and get all your homework done in peace.",
            "success": "You avoid it neatly all week.",
            "mild_success": "You only pass it twice.",
            "mild_failure": "The long way goes past two PE lessons in a row.",
            "failure": "The glow can be seen round corners.",
            "critical_failure": "You're caught in a corridor you shouldn't be in, and the cup is named as your reason.",
            "effects": {"stress": "-S", "intelligence": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
