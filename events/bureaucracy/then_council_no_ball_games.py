# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_council_no_ball_games [bureaucracy/after_council_no_ball_games.py]: captain_a_team on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows after_council_no_ball_games, when "captain_a_team" went badly.

EVENT = {
    "id": "then_council_no_ball_games",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_council_no_ball_games",
        "option": "captain_a_team",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Captain's Bad Day",
    "description": "Your **turn as captain in the sock league** had a painful moment. Your team has gathered on the green with flasks and serious faces to talk about training.",
    "options": [
        {
            "label": "Run a hard session",
            "description": "Lunges. Catches. More lunges.",
            "critical_success": "They're transformed. Next match they don't drop a single sock and they carry you home.",
            "success": "A sweaty, cheerful hour. Everyone improves.",
            "mild_success": "They train, mostly by sitting and discussing it.",
            "mild_failure": "You pull something showing them how.",
            "failure": "The socks get wet and weigh a ton.",
            "critical_failure": "The whole team limps and votes for a new captain.",
            "effects": {"fitness": "+M"},
            "failure_effects": {"health": "-S"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Give a rousing speech",
            "description": "There is no shame in a sock.",
            "critical_success": "Grown people weep. They paint your name on a banner.",
            "success": "Spirits are restored.",
            "mild_success": "They're roused, briefly.",
            "mild_failure": "You lose your thread at 'and another thing'.",
            "failure": "The other team hears and copies your best line.",
            "critical_failure": "They're so roused that they charge the No Ball Games sign and a warden takes names.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Hand over the armband",
            "description": "Let someone else drop things.",
            "critical_success": "The new captain is a marvel and dedicates every win to you.",
            "success": "You play for fun again and it's lovely.",
            "mild_success": "You give advice from the side, constantly.",
            "mild_failure": "Nobody wants it and it goes back on your arm.",
            "failure": "The new captain benches you.",
            "critical_failure": "The team splits in two, each wanting you to ref.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
