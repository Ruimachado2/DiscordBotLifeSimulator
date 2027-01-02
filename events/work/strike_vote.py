# --- Story links (written by writer_tools.story_links: don't edit) ---
# Always books:
#   work_picket [work/picket.py]: any option (next day), if its conditions hold
# --- End of story links ---

# The vote. The picket line follows.

EVENT = {
    "id": "work_strike_vote",
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {
        "flags": [
            "has_job",
        ],
    },
    "once": True,
    "followup": {
        "event": "work_picket",
        "in_days": 1,
    },
    "weight": 0.6,
    "title": "Ballot Box in the Break Room",
    "description": "The staff are voting on a strike, mostly because the second kettle was taken away. All eyes turn to you.",
    "options": [
        {
            "label": "Give a big speech",
            "key": "give_a_rousing_speech",
            "description": "For the kettle!",
            "critical_success": "They weep. Somebody makes a banner of your face.",
            "success": "Nearly everyone votes yes. They lift you on to a swivel chair.",
            "mild_success": "A narrow yes, and some applause.",
            "mild_failure": "They vote yes, mainly to stop you talking.",
            "failure": "Your speech is met by one cough. The strike goes ahead anyway.",
            "critical_failure": "You get carried away and insult the biscuit tin, which was on your side.",
            "effects": {
                "social": "+M",
            },
            "checks": {
                "social": 1,
            },
            "failure_effects": {
                "social": "-S",
            },
        },
        {
            "label": "Vote quietly and go home",
            "description": "Keep your head down.",
            "critical_success": "You're home early with the last of the biscuits.",
            "success": "Nobody notices you at all. Bliss.",
            "mild_success": "A quiet vote. A quiet evening.",
            "mild_failure": "You're spotted leaving and made to paint strike signs.",
            "failure": "Both sides think you're the other side.",
            "critical_failure": "You post your vote in the suggestion box, signed.",
            "effects": {
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Tell the boss what's planned",
            "description": "Try to please the boss.",
            "critical_success": "A fat bonus and a promise of secrecy that holds.",
            "success": "Your boss remembers this at bonus time.",
            "mild_success": "A grateful nod, and some cold looks.",
            "mild_failure": "Thanks, says your boss, and nothing else.",
            "failure": "Your boss forgets your name and remembers the leak.",
            "critical_failure": "Your boss was in the union. Everyone finds out.",
            "effects": {
                "social": "-M",
                "job_performance": "+M",
            },
            "performance_lost": {
                "critical_failure": "-M",
            },
            "money_gained": {
                "success": "+M",
                "critical_success": "+L",
            },
            "conduct": "shifty",
        },
    ],
}
