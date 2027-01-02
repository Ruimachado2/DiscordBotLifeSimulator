# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   affair_open_invitation [affairs/open_invitation.py]: go_home_with_partner on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows affair_open_invitation, when "go_home_with_partner" went badly.

EVENT = {
    "id": "after_affair_open_invitation",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "affair_open_invitation",
        "option": "go_home_with_partner",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {"partner": ["dating", "married"], "flags": ["open_relationship"]},
    "title": "The Three Invitations",
    "description": "You were allowed to kiss someone else at that party, but went home with your partner instead, and it didn't go smoothly. Now **three identical invitations** have arrived, from the three charming friends, who are holding a board game night.",
    "options": [
        {
            "label": "Go and play",
            "description": "It's only board games.",
            "critical_success": "You win three games in a row and go home with new friends and a very good story, which you tell honestly.",
            "success": "It really is only board games. You have a lovely, noisy evening.",
            "mild_success": "Nice people, very long rules. You leave before the end.",
            "mild_failure": "All three of them cheat, charmingly. You lose your bus fare on a side bet.",
            "failure": "You spend the whole night explaining why you went home early last time.",
            "critical_failure": "The game is called 'Who Would You Choose?' and you're the board.",
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_lost": {"mild_failure": "-XS"},
        },
        {
            "label": "Say no, thank you",
            "key": "send_your_regrets",
            "description": "Politely, once, and mean it.",
            "critical_success": "Your note is so kind that they send round a cake and want nothing in return.",
            "success": "They take it well. You feel clear-headed for the first time since the party.",
            "mild_success": "They reply 'another time!', which is friendly and a bit worrying.",
            "mild_failure": "You rewrite the note nine times and it still sounds like a maybe.",
            "failure": "They think it's a riddle and turn up to solve it.",
            "critical_failure": "You send it to the wrong number. The whole party's group chat has opinions.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
        },
        {
            "label": "Have your own games night",
            "description": "Invite your own people instead.",
            "critical_success": "It's such a good night that half the street asks when the next one is.",
            "success": "Crisps, cards and nobody gazing meaningfully at anybody. Bliss.",
            "mild_success": "Only two people come, but they're good ones.",
            "mild_failure": "Someone turns the table over during a fight about a hotel in the game.",
            "failure": "Nobody can come. You play a card game on your own and lose.",
            "critical_failure": "The three friends hear about it and arrive with their own dice.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
        },
    ],
}
