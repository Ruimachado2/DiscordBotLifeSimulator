# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   home_power_cut_board_games [home_life/power_cut_board_games.py]: tell_ghost_stories on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows home_power_cut_board_games, when "tell_ghost_stories" went badly.

EVENT = {
    "id": "after_home_power_cut_board_games_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "home_power_cut_board_games",
        "option": "tell_ghost_stories",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Ghost Story Gets About",
    "description": "Your **ghost story** in the power cut left people very scared. People have heard about it since, and a small group is on your step, wanting to know how it ends.",
    "options": [
        {
            "label": "Give it a happy ending",
            "description": "Calm them all down",
            "critical_success": "The ghost turns out to be a lonely baker. There are tears, hugs and, soon after, scones.",
            "success": "Your gentle ending lets everyone sleep again, including you.",
            "mild_success": "Most are soothed. One still asks what happened to the dog.",
            "mild_failure": "Your happy ending sounds suspicious, and they think you're hiding something.",
            "failure": "You forget the plot halfway and invent a second ghost.",
            "critical_failure": "Your calm voice is so eerie that two of them run home and lock the door.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "critical_failure": {"neighbours": "-1"},
            },
        },
        {
            "label": "Sell tickets for part two",
            "description": "Candles, cushions, a hat",
            "critical_success": "A full house, everyone stands and claps, and you get a jar full of money. You are a sensation.",
            "success": "Part two thrills them and there is a nice amount of money in the hat.",
            "mild_success": "A small crowd and a few coins. One person knows the twist.",
            "mild_failure": "Your big scare is ruined by the doorbell. People ask for their money back politely.",
            "failure": "Nobody is scared and you refund everyone, plus the price of squash.",
            "critical_failure": "A candle catches the curtain at the climax. It's the most frightening thing all night.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
        },
        {
            "label": "Admit you made it up",
            "description": "It was mostly the radiator",
            "critical_success": "Your frankness is so warmly received that everyone confesses their own silly fear. Friendships are made.",
            "success": "Relief all round. Someone laughs until they need to sit down.",
            "mild_success": "They believe you, apart from the bit with the knocking.",
            "mild_failure": "'That's what a haunted person would say,' says one, backing away.",
            "failure": "Nobody accepts it. A sprig of herbs appears on your door handle.",
            "critical_failure": "As you say it, something knocks three times. It's the boiler. Nobody stays to hear that.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
        },
    ],
}
