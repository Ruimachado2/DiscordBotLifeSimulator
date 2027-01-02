# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   museum_sit_for_portrait [museum/sit_for_portrait.py]: ask_for_a_small_one on a win (in 2 to 8 days)
# --- End of story links ---

# Follows museum_sit_for_portrait, when "ask_for_a_small_one" went well.

EVENT = {
    "id": "after_museum_sit_for_portrait",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "museum_sit_for_portrait",
        "option": "ask_for_a_small_one",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "conditions": {"form": "human"},
    "title": "Opening Night",
    "description": "You sat for a very small portrait and none of you was lost to it. Now the painter is putting that **little painting of you** in her new show, and wants you at the opening night.",
    "options": [
        {
            "label": "Stand beside it",
            "description": "Compare and contrast",
            "critical_success": "Guests are charmed by the pair of you, and a collector pays you a fee just to pose again.",
            "success": "A lovely evening of being admired twice.",
            "mild_success": "People say the little one is better looking.",
            "mild_failure": "You're asked to stand very still, for hours.",
            "failure": "You and the portrait sneeze at the same moment. People talk.",
            "critical_failure": "Somebody buys you by mistake and argues about the refund all night.",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Ask what's in her paint",
            "description": "Professional curiosity",
            "critical_success": "She shows you everything and you learn to mix a colour nobody has seen. She pays you for the recipe.",
            "success": "A fascinating chat about ears and brown paint.",
            "mild_success": "She tells you half and winks.",
            "mild_failure": "She says 'sitters', and won't elaborate.",
            "failure": "You knock a jar and your shoe turns permanently pink.",
            "critical_failure": "You touch a wet canvas and can't feel your thumb until Friday.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-XS"},
        },
        {
            "label": "Stick to the nibbles",
            "description": "Art is hungry work",
            "critical_success": "You discover the best cheese straws in the county and make two good friends by the table.",
            "success": "Plenty of snacks and no sitting.",
            "mild_success": "Lovely nibbles, long speeches.",
            "mild_failure": "The olives were a still life.",
            "failure": "You eat a wax apple in front of the artist.",
            "critical_failure": "You walk backwards into a painting stand and knock over six paintings. All of them complain.",
            "effects": {"happiness": "+S", "health": "+XS"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
    ],
}
