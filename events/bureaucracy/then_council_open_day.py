# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_council_open_day [bureaucracy/after_council_open_day.py]: draw_it_fair_and_square on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_council_open_day, when "draw_it_fair_and_square" went well.

EVENT = {
    "id": "then_council_open_day",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_council_open_day",
        "option": "draw_it_fair_and_square",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Town's Honest Hands",
    "description": "You **drew that raffle fair and square**, and people noticed. Now two stallholders at the market both claim the same marvellous pitch, and they'll only trust you to settle it.",
    "options": [
        {
            "label": "Toss a coin",
            "description": "No favourites, no arguing.",
            "critical_success": "It lands on its edge. Both agree it's a sign, share the pitch and give you a basket of goods.",
            "success": "Heads it is. They shake hands.",
            "mild_success": "Tails, best of three, tails again. Settled.",
            "mild_failure": "The coin goes down a drain.",
            "failure": "The loser asks to see both sides for ten minutes.",
            "critical_failure": "The coin lands in a pie and you must buy the pie.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-XS"},
        },
        {
            "label": "Hear them both out",
            "description": "Properly, with a clipboard.",
            "critical_success": "Your judgement is so wise that they're still quoting it. One bakes you a cake and so does the other.",
            "success": "A fair split that both can live with.",
            "mild_success": "A grudging truce till Saturday.",
            "mild_failure": "They're still talking at closing time.",
            "failure": "Each thinks you favoured the other.",
            "critical_failure": "They unite against you.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "honest",
        },
        {
            "label": "Offer to run the stall yourself",
            "description": "Then neither gets it.",
            "critical_success": "Your stall of odds and ends sells out and they both ask to work for you.",
            "success": "A few sales and no more quarrel.",
            "mild_success": "You sell one lampshade.",
            "mild_failure": "You stand in the drizzle selling nothing.",
            "failure": "They both want rent.",
            "critical_failure": "Your table collapses with other people's china on it.",
            "effects": {"social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-M"},
        },
    ],
}
