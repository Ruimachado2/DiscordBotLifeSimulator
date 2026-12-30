# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   chase_bingo_jackpot [chases/bingo_jackpot.py]: become_the_caller on a loss (in 2 to 8 days)
# May book:
#   then_chase_bingo_jackpot [chases/then_chase_bingo_jackpot.py]: buy_a_round_of_teas on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows chase_bingo_jackpot, when "become_the_caller" went badly.

EVENT = {
    "id": "after_chase_bingo_jackpot",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "chase_bingo_jackpot",
        "option": "become_the_caller",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "title": "The Bingo Appeal",
    "description": "Your **turn as the bingo caller** did not go down well. A deputation from the Thursday club has arrived with handbags and a list of grievances, headed by Doris.",
    "options": [
        {
            "label": "Practise and try again",
            "description": "Two fat ladies, all night",
            "critical_success": "Your comeback is flawless. Doris rises to her feet and they make you honorary caller.",
            "success": "A clean game and all is forgiven.",
            "mild_success": "A few stumbles, but the handbags stay lowered.",
            "mild_failure": "You call 'Kelly's eye' for everything.",
            "failure": "The ball machine jams and sprays the front row.",
            "critical_failure": "You call a full house that isn't and there's a stampede for the prize table.",
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
        },
        {
            "label": "Buy a round of teas",
            "description": "Peace through biscuits",
            "critical_success": "They're so charmed that they let you win the meat raffle.",
            "success": "Teas all round and the grudge dissolves.",
            "mild_success": "They drink the tea and keep one grievance.",
            "mild_failure": "You forget who takes sugar.",
            "failure": "They order cake as well, lots of it.",
            "critical_failure": "The tray goes over Doris, and her cardigan must be replaced.",
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_lost": {
                "critical_success": "-S",
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-M",
            },
        },
        {
            "label": "Avoid Thursdays",
            "description": "A new hobby, far away",
            "critical_success": "You take up something gentle and discover you're rather good. Nobody brings a handbag to it.",
            "success": "Thursdays are peaceful now.",
            "mild_success": "You only bump into Doris once.",
            "mild_failure": "Doris moves her shopping day to match yours.",
            "failure": "They hiss numbers at you in the street.",
            "critical_failure": "They hold a special Friday session on your front lawn.",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
        },
    ],
}
