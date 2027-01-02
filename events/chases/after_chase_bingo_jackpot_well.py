# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   chase_bingo_jackpot [chases/bingo_jackpot.py]: become_the_caller on a win (in 2 to 8 days)
# --- End of story links ---

# Follows chase_bingo_jackpot, when "become_the_caller" went well.

EVENT = {
    "id": "after_chase_bingo_jackpot_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "chase_bingo_jackpot",
        "option": "become_the_caller",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Rival Hall",
    "description": "Word of your turn as bingo caller has spread. A woman in dark glasses from **the hall across town** wants to poach you, and she's brought a tin of shortbread.",
    "options": [
        {
            "label": "Stay loyal",
            "description": "Thursdays are Thursdays",
            "critical_success": "The regulars hear and are so touched that they collect money just for you.",
            "success": "The woman leaves. The shortbread stays.",
            "mild_success": "You stay, though you do think about the shortbread.",
            "mild_failure": "Nobody at your end believes you turned her down.",
            "failure": "She tells everyone you begged her for the job.",
            "critical_failure": "She takes the tin back and somehow your coat with it.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": 15, "social": "-S"},
            "conduct": "honest",
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Call for both",
            "description": "Who's to know?",
            "critical_success": "Two halls, two fees and two sets of adoring fans. You're a star.",
            "success": "You manage both and pocket the difference.",
            "mild_success": "You manage, but call 'two little ducks' in your sleep.",
            "mild_failure": "You call the wrong hall's jackpot.",
            "failure": "Both halls find out on the same night.",
            "critical_failure": "Eighty pensioners corner you in the car park and you pay back every penny, plus biscuits.",
            "effects": {"social": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "checks": {"social": 1},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": -140},
        },
        {
            "label": "Challenge her to a calling contest",
            "key": "challenge_her_to_a_call_off",
            "description": "The best bingo caller wins",
            "critical_success": "Your 'legs eleven' brings the house down. She concedes and hands you the prize purse.",
            "success": "You win on style.",
            "mild_success": "A draw. You both share the shortbread.",
            "mild_failure": "She has rhymes you've never heard.",
            "failure": "You lose your place among the number balls.",
            "critical_failure": "You drop the ball cage and ninety balls roll to the door, and you have to pay for the damage.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
