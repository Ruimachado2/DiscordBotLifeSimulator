# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pub_team_name [pub_life/team_name.py]: a_dreadful_pun on a big win (in 2 days)
# --- End of story links ---

# The Other Table Want a Word

EVENT = {
    "id": "pub_rival_table",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Other Table Want a Word",
    "description": "Since your pun took the quiz, the reigning champions have been glaring over their halves. Their captain has pushed a beer mat towards you. It says 'REMATCH'.",
    "after": {
        "event": "pub_team_name",
        "option": "a_dreadful_pun",
        "outcome": "big_win",
        "in_days": 2,
    },
    "options": [
        {
            "label": "Accept the rematch",
            "description": "Double or nothing on pride.",
            "critical_success": "You crush them. They ask to join your team and carry your coats.",
            "success": "You win again. The beer mat is framed behind the bar.",
            "mild_success": "A tie, settled by a disputed question about newts, just in your favour.",
            "mild_failure": "You lose on the tie-break, politely.",
            "failure": "They've swapped in a retired vicar who knows everything.",
            "critical_failure": "You lose so badly the loser's forfeit is buying their entire table a round.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Study the almanac first",
            "description": "All of it.",
            "critical_success": "You know the length of every river. The pub stands for you.",
            "success": "Your cramming works beautifully.",
            "mild_success": "You learn a great deal about sheep, and one question is about sheep.",
            "mild_failure": "Everything you learned was from the 1962 edition.",
            "failure": "You doze off over question three.",
            "critical_failure": "You answer every question with a fact about eels and are asked to leave.",
            "conditions": {"personality": {"curious": {"min": 1}}},
            "checks": {"intelligence": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+L"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Offer to merge teams",
            "description": "Peace in our time.",
            "critical_success": "The merged team is unstoppable and you're elected captain by beer mat.",
            "success": "A warm handshake and a stronger side.",
            "mild_success": "They agree, but keep their own pencil.",
            "mild_failure": "They think about it at great length and then say no.",
            "failure": "Both teams argue over the name until closing.",
            "critical_failure": "Your own team defects to them and leaves you with the pencil.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
