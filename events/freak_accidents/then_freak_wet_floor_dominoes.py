# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_freak_wet_floor_dominoes [freak_accidents/after_freak_wet_floor_dominoes.py]: move_them_somewhere_safer on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_freak_wet_floor_dominoes, when "move_them_somewhere_safer" went well.

EVENT = {
    "id": "then_freak_wet_floor_dominoes",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_freak_wet_floor_dominoes",
        "option": "move_them_somewhere_safer",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "Caution: Promotion",
    "description": "Your **tidying of the wet floor signs** was noticed by the cleaning supervisor. She stops you by the fountain, holding one bright yellow work vest. 'We've a spill on level two,' she says, 'and there's nobody sensible to help.'",
    "options": [
        {
            "label": "Put on the work vest",
            "key": "put_on_the_tabard",
            "description": "Duty calls.",
            "critical_success": "You handle it so well that the shopping centre pays you for the day and lets you keep the vest.",
            "success": "Spill contained, signs placed, shoppers safe.",
            "mild_success": "You mop most of it and spread the rest thinly.",
            "mild_failure": "The mop bucket has one wheel that goes its own way.",
            "failure": "You slip on the very thing you came to mop.",
            "critical_failure": "You push the bucket down the escalator and are billed for the pretzel stand.",
            "effects": {"social": "+S", "happiness": "+S", "money": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"fitness": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Direct the crowd",
            "description": "Leave the mopping to others.",
            "critical_success": "Your arm signals are so fine that a queue forms just to be sent the long way round.",
            "success": "Everyone goes round. Not one wet shoe.",
            "mild_success": "Most go round. One walks straight through, on principle.",
            "mild_failure": "Two pensioners say you have no right to tell them where to go.",
            "failure": "You send everyone into the stock room.",
            "critical_failure": "The crowd meets itself coming the other way and nobody can move until teatime.",
            "effects": {"social": "+M", "intelligence": "+S", "stress": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "checks": {"social": 1},
        },
        {
            "label": "Say you were only passing",
            "description": "No work vests, thank you.",
            "critical_success": "She sighs, says she understands, and gives you a free coffee token anyway.",
            "success": "She finds somebody else. You wander on, content.",
            "mild_success": "She lets you go after you hold one sign for a minute.",
            "mild_failure": "She looks so tired that you feel dreadful all the way home.",
            "failure": "You walk off straight through the spill.",
            "critical_failure": "You walk off into the spill, legs in the air, in front of her.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
        },
    ],
}
