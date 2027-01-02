# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   net_theme_tune [internet_fame/theme_tune.py]: play_along on a loss (in 2 to 8 days)
# May book:
#   then_net_theme_tune [internet_fame/then_net_theme_tune.py]: do_your_own_stunts on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows net_theme_tune, when "play_along" went badly.

EVENT = {
    "id": "after_net_theme_tune",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "net_theme_tune",
        "option": "play_along",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Blooper Episode",
    "description": "Playing along with your theme tune series ended with your blunder in the show. The maker now wants to film **a whole special built around your mishaps**.",
    "options": [
        {
            "label": "Do your own stunts",
            "description": "Commit to the clumsiness.",
            "critical_success": "You fall over so gracefully that a comedy group begs you to join.",
            "success": "Big laughs, on purpose this time. Much better.",
            "mild_success": "It works, with one bruise.",
            "mild_failure": "Your deliberate trips look deliberate.",
            "failure": "You land on the sausage roll.",
            "critical_failure": "You knock over the whole bus stop and the council send a letter about it.",
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"health": "-S"},
            "checks": {"fitness": 1},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Ask for a heroic ending",
            "description": "You've earned one.",
            "critical_success": "At the end you walk into the sunset with loud trumpets playing, and you cry a bit.",
            "success": "A dignified last scene. The comments are kind.",
            "mild_success": "You get a heroic ending with one small wobble.",
            "mild_failure": "The heroic music stops for a squelch.",
            "failure": "A gull takes your pasty at the climax.",
            "critical_failure": "Your heroic stride takes you off the end of the kerb and into season two.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Retire from the screen",
            "description": "No more episodes.",
            "critical_success": "You leave the show so charmingly that the maker films pigeons instead and thanks you.",
            "success": "A quiet exit. The bus stop is just a bus stop again.",
            "mild_success": "You retire, with one last reluctant wave.",
            "mild_failure": "The wave is filmed, naturally.",
            "failure": "The maker hires someone to play you, badly.",
            "critical_failure": "The retirement is announced with a montage of every time you've stumbled.",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
