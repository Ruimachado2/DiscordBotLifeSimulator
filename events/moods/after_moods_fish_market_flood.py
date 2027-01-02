# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   moods_fish_market_flood [moods/fish_market_flood.py]: run on a win (in 2 to 8 days)
# --- End of story links ---

# Follows moods_fish_market_flood, when "run" went well.

EVENT = {
    "id": "after_moods_fish_market_flood",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "moods_fish_market_flood",
        "option": "run",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Recruited for the Relay",
    "description": "The fishmongers, who sell fish at the market, saw you outrun that wave of mackerel. They have never seen legs like yours, and they want you for the **market sellers' relay race**, where you pass on a fish instead of a stick.",
    "options": [
        {
            "label": "Run the last part",
            "key": "run_the_anchor_leg",
            "description": "All the glory, all the pressure",
            "critical_success": "You come from last to first, haddock aloft. There's a cash prize and your share is generous.",
            "success": "A fine finish and a proud second place.",
            "mild_success": "You finish, smelling strongly of fish.",
            "mild_failure": "The haddock is slippery. You go back for it twice.",
            "failure": "You run the wrong way with great speed.",
            "critical_failure": "You skid on the ice and take out the whole cheese stall.",
            "effects": {"fitness": "+M", "happiness": "+M"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+M", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
            "critical_failure_effects": {"health": -25},
        },
        {
            "label": "Coach the fishmongers",
            "description": "Teach them how you run",
            "critical_success": "They win by a mile and give you free fish for as long as you can bear it.",
            "success": "They get much better. Someone buys you a hot drink.",
            "mild_success": "They're still slow, but very enthusiastic.",
            "mild_failure": "They don't listen to anyone without a stripy apron.",
            "failure": "Your demonstration ends in the lobster tank.",
            "critical_failure": "Your top tip, 'panic more', causes a stampede.",
            "effects": {"social": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
        },
        {
            "label": "Hand out water and watch",
            "description": "No more running near fish",
            "critical_success": "You have a lovely afternoon and win a prize draw.",
            "success": "A pleasant day out.",
            "mild_success": "Nice, apart from the smell.",
            "mild_failure": "Somebody calls you a coward with a cod.",
            "failure": "You're splashed by every runner.",
            "critical_failure": "You're made to be the finishing line and are run over by a man with a crate.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
            "critical_failure_effects": {"health": -30},
        },
    ],
}
