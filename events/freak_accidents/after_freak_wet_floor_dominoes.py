# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   freak_wet_floor_dominoes [freak_accidents/wet_floor_dominoes.py]: film_it on a loss (in 2 to 8 days)
# May book:
#   then_freak_wet_floor_dominoes [freak_accidents/then_freak_wet_floor_dominoes.py]: move_them_somewhere_safer on a win (in 2 to 8 days)
# --- End of story links ---

# Follows freak_wet_floor_dominoes, when "film_it" went badly.

EVENT = {
    "id": "after_freak_wet_floor_dominoes",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "freak_wet_floor_dominoes",
        "option": "film_it",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "Take Two",
    "description": "Your attempt to **film the falling wet floor signs** did not go to plan. At the shopping centre the signs are out again, all hundred of them, in one long, tempting line.",
    "options": [
        {
            "label": "Get the perfect shot",
            "description": "Redemption on camera.",
            "critical_success": "One flawless take, end to end. It is shared everywhere and a sign company pays you.",
            "success": "A smooth, soothing clip that people watch twice.",
            "mild_success": "You miss the start but the finish is lovely.",
            "mild_failure": "Nobody knocks one over, and you wait until closing.",
            "failure": "A cleaner stands in front of you for the whole run.",
            "critical_failure": "You lean in for a close-up and drop your phone under the lot.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Push the first one",
            "description": "You know you want to.",
            "critical_success": "A perfect cascade, and every shopper claps. Nobody even asks who did it.",
            "success": "Down they go, one by one. Deeply satisfying.",
            "mild_success": "It stops at sign fifty. Still good.",
            "mild_failure": "You are seen, mid-push.",
            "failure": "You are made to stand all hundred up again.",
            "critical_failure": "The line turns a corner into a display of mugs, and the mugs are yours now.",
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": "+M"},
            "conduct": "selfish",
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Move them somewhere safer",
            "description": "Be a good citizen.",
            "critical_success": "The cleaner is overjoyed and treats you to a pastry from her own bag.",
            "success": "You help stack them and feel very sensible.",
            "mild_success": "You move twenty before losing interest.",
            "mild_failure": "They were there for a reason. You find it with your foot.",
            "failure": "A security guard asks why you are taking the signs.",
            "critical_failure": "You topple the whole stack onto a kiosk of phone cases.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
