# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   money_forgotten_gift_card [money_madness/forgotten_gift_card.py]: give_it_to_a_friend on a win (in 2 to 8 days)
# --- End of story links ---

# Follows money_forgotten_gift_card, when "give_it_to_a_friend" went well.

EVENT = {
    "id": "after_money_forgotten_gift_card_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "money_forgotten_gift_card",
        "option": "give_it_to_a_friend",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Return Present",
    "description": "You **gave the gift card to a friend**, and they were delighted, or at least nice about it. Now they've turned up with a present for you, and it's suspiciously large.",
    "options": [
        {
            "label": "Open it gratefully",
            "description": "Practise your surprised face",
            "critical_success": "It's the very thing you've wanted for ages. You both cry a bit and stay up talking.",
            "success": "A thoughtful present and a long, happy chat.",
            "mild_success": "It's a decorative bowl. You say all the right things.",
            "mild_failure": "It's a life-size china dog, and they want to see where you will keep it.",
            "failure": "Your face does something before you can stop it.",
            "critical_failure": "You drop it on your foot, breaking both, more or less.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "conduct": "kind",
        },
        {
            "label": "Outdo them",
            "description": "A bigger present, at once",
            "critical_success": "Your present is so perfect that they give up the contest, and you laugh about it together for ages.",
            "success": "They love it. Everyone is happy and your friendship is stronger.",
            "mild_success": "You end up about even, both slightly poorer.",
            "mild_failure": "They'd already bought the same thing for you.",
            "failure": "They take it as a challenge and you will both have no money by spring.",
            "critical_failure": "You spend far too much and they look worried about you.",
            "effects": {"happiness": "+S", "social": "+M"},
            "failure_effects": {"stress": 20},
            "money_lost": {
                "critical_success": "-S",
                "success": "-S",
                "mild_success": "-M",
                "mild_failure": "-M",
                "failure": "-M",
                "critical_failure": "-L",
            },
        },
        {
            "label": "Suggest no more gifts",
            "description": "An agreement about presents",
            "critical_success": "They're hugely relieved, and you swap presents for a standing supper, which is far better.",
            "success": "A sensible deal, agreed over a biscuit.",
            "mild_success": "They agree, except for birthdays, Christmas and Tuesdays.",
            "mild_failure": "They agree sadly and take the parcel home.",
            "failure": "It sounds as if you hated the card.",
            "critical_failure": "They think you're ending the friendship and it takes a lot of tea to fix.",
            "effects": {"stress": "-M", "social": "+XS"},
            "failure_effects": {"social": "-M", "stress": "+S"},
            "conduct": "honest",
        },
    ],
}
