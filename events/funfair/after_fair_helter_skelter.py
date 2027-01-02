# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fair_helter_skelter [funfair/helter_skelter.py]: down_head_first on a win (in 2 to 8 days)
# May book:
#   then_fair_helter_skelter [funfair/then_fair_helter_skelter.py]: coach_the_others on a win (in 2 to 8 days)
# --- End of story links ---

# Follows fair_helter_skelter, when "down_head_first" went well.

EVENT = {
    "id": "after_fair_helter_skelter",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "fair_helter_skelter",
        "option": "down_head_first",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "adult",
        "senior",
    ],
    "title": "Your Mat Is Waiting",
    "description": "You went down the helter-skelter head first and lived to tell it. Word has reached the fairground man, who has **saved mat number seven for you** and chalked your name on it.",
    "options": [
        {
            "label": "Go again, faster",
            "description": "Rub candle wax on the mat.",
            "critical_success": "You set an unofficial record and they ring a bell in your honour.",
            "success": "A lightning-fast run. The queue cheers you off the end.",
            "mild_success": "Fast enough, with a wobble on the last bend.",
            "mild_failure": "The wax is patchy and you stick halfway, squeaking.",
            "failure": "You spin round and arrive backwards, very surprised.",
            "critical_failure": "You leave the slide at the top bend with a fresh mat and no brakes, sail over the coconut shy and meet the church weathercock. It doesn't give.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": "-S"},
            "checks": {"fitness": 1},
            "deadly": "Fired off the end of a helter-skelter",
        },
        {
            "label": "Coach the others",
            "description": "Pass on your wisdom.",
            "critical_success": "Your pupils fly. The fairground man offers you a toffee apple for life.",
            "success": "Several nervous people go down smiling thanks to you.",
            "mild_success": "Your advice mostly helps. One goes down sideways.",
            "mild_failure": "Your technique is hard to explain and you end up miming on the stairs.",
            "failure": "You talk so long that the queue turns on you.",
            "critical_failure": "Your whole class goes down at once and arrives as a single knot.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Quit while you're ahead",
            "description": "Hand back the mat with a bow.",
            "critical_success": "The fairground man is so moved that he gives you the mat to keep and a bag of candyfloss.",
            "success": "A dignified retirement. People remember you as fearless.",
            "mild_success": "You retire, though a child says 'chicken' very quietly.",
            "mild_failure": "Nobody believes you ever did it.",
            "failure": "He has already sold tickets to watch you, and there is grumbling.",
            "critical_failure": "The crowd chants until your only way off the platform is down, and you go feet first, shrieking.",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
