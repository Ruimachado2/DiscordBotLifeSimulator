# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   net_reaction_face [internet_fame/reaction_face.py]: hide_indoors_until_it_blows_over on a win (in 2 to 8 days)
# May book:
#   then_net_reaction_face [internet_fame/then_net_reaction_face.py]: give_them_your_wisdom on a win (in 2 to 8 days)
# --- End of story links ---

# Follows net_reaction_face, when "hide_indoors_until_it_blows_over" went well.

EVENT = {
    "id": "after_net_reaction_face",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "net_reaction_face",
        "option": "hide_indoors_until_it_blows_over",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The New Face",
    "description": "You kept your head down until the worst of your reaction-picture fame blew over. Now there's a fresh one, and its owner is at your door, **asking how you survived**.",
    "options": [
        {
            "label": "Give them your wisdom",
            "description": "Tea, curtains, patience.",
            "critical_success": "They follow your advice to the letter, and bring you a hamper once it's over.",
            "success": "They go home much calmer. You feel wise.",
            "mild_success": "They take some of it on board.",
            "mild_failure": "They only take away the bit about biscuits.",
            "failure": "They film your advice and you're both trending.",
            "critical_failure": "They tell everyone where you live, and the old picture comes back with it.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "kind",
        },
        {
            "label": "Let them hide at yours",
            "description": "Two faces, one sofa.",
            "critical_success": "A splendid week of films and toast, and you part as friends for life.",
            "success": "Good company, and nobody finds either of you.",
            "mild_success": "It's fine, though they use all the milk.",
            "mild_failure": "They make the face at your cooking.",
            "failure": "They never stop checking their phone and reading it out.",
            "critical_failure": "A crowd finds them, finds you and photographs the pair of you as a set.",
            "effects": {"social": "+L"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
        },
        {
            "label": "Pretend it wasn't you",
            "description": "Different person entirely.",
            "critical_success": "They're so convinced that you half believe it yourself, and sleep wonderfully.",
            "success": "They apologise for the mix-up and go.",
            "mild_success": "They go, looking doubtful.",
            "mild_failure": "You pull the face without meaning to.",
            "failure": "They hold your own picture up next to you.",
            "critical_failure": "Their film of your denial becomes more popular than either picture.",
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "conduct": "shifty",
        },
    ],
}
