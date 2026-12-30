# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_witch_wants_them_back [cast/witch_wants_them_back.py]: threaten_her_with_a_lily_pad on a win (in 2 to 8 days)
# --- End of story links ---

# Follows cast_witch_wants_them_back, when "threaten_her_with_a_lily_pad" went well.

EVENT = {
    "id": "after_cast_witch_wants_them_back",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "cast_witch_wants_them_back",
        "option": "threaten_her_with_a_lily_pad",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {"cast": {"witch": "met"}, "form": "human", "flags": ["witch_powers"]},
    "title": "The Peace Offering",
    "description": "One wave of a lily pad and Old Agnes Nettle backed right down. Now there's a basket on your step, a very nervous marrow inside it, and a card: **'No hard feelings? Please? Not a frog?'**",
    "options": [
        {
            "label": "Accept graciously",
            "description": "And mean it.",
            "critical_success": "She's so relieved that she tells you where her rainy-day money grows, and insists you pick some.",
            "success": "You shake hands over the gate. The street breathes out.",
            "mild_success": "You accept, but she still flinches when you sneeze.",
            "mild_failure": "The marrow is off.",
            "failure": "She takes your smile for a threat and sends a second basket, and a third.",
            "critical_failure": "The marrow was a test. It was somebody she knew.",
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Ask for more",
            "description": "She's clearly in a giving mood.",
            "critical_success": "She pays up without a murmur and throws in her second-best broom.",
            "success": "A small weekly tribute of eggs. You feel like royalty.",
            "mild_success": "You get one more marrow.",
            "mild_failure": "She asks for a receipt, then disputes it.",
            "failure": "She complains to the whole queue at the bakery.",
            "critical_failure": "She finds her courage and calls in every favour the street owes her.",
            "effects": {"money": "+M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "conduct": "selfish",
            "standing": {"failure": {"neighbours": "-1"}},
        },
        {
            "label": "Set her mind at rest",
            "description": "Put the lily pad on the compost in front of her.",
            "critical_success": "She weeps, hugs you and teaches you how to get any stain out of anything. It's true magic of the ordinary kind.",
            "success": "She relaxes for the first time in days and puts the kettle on for you both.",
            "mild_success": "She relaxes, mostly.",
            "mild_failure": "She thinks you've got a spare.",
            "failure": "The lily pad blows back onto her shoe and she shrieks.",
            "critical_failure": "She sees you've let your guard down and comes round to stay until midnight.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "kind",
        },
    ],
}
