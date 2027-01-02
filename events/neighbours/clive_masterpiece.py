# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   neighbour_hedge_war [neighbours/hedge_war.py]: invite_clive_round_for_tea on a big win (in 6 to 15 days)
# --- End of story links ---

# Clive, now a friend, wants help with his greatest hedge.

EVENT = {
    "id": "neighbour_clive_masterpiece",
    "title": "Clive's Masterpiece",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "after": {
        "event": "neighbour_hedge_war",
        "option": "invite_clive_round_for_tea",
        "outcome": ["success", "critical_success"],
        "in_days": [
            6,
            15,
        ],
    },
    "description": "Clive, your new hedge friend, is at the door with two pairs of garden shears and tears in his eyes. He's been invited to the County Topiary Show, where people cut hedges into shapes. 'I want to do the two of us,' he says. 'Having tea. Life size. I can't do my own side.'",
    "options": [
        {
            "label": "Cut the hedge with him",
            "key": "clip_alongside_him",
            "description": "Friends cut hedges together.",
            "critical_failure": "You cut the head off hedge-Clive in front of the judge. Real Clive goes very quiet and very pale.",
            "failure": "Your teapot looks like a cabbage with a handle. Clive is brave about it.",
            "mild_failure": "It's recognisably two people, or one large dog.",
            "mild_success": "A good effort. You win a small prize and a biscuit.",
            "success": "Second place. Clive cries into a cup of tea, in both the hedge and real life.",
            "critical_success": "First place. The prize is money, a rosette and a man from a magazine who calls you 'a duo'.",
            "checks": {
                "fitness": 1,
                "social": 1,
            },
            "effects": {
                "happiness": "+L",
                "money": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Just sit and be the model",
            "description": "Hold very still with a cup.",
            "critical_failure": "You fall asleep with your mouth open. He copies it exactly.",
            "failure": "You get cramp and the hedge-you pulls a very painful face.",
            "mild_failure": "Six hours holding a cup. The likeness is fair.",
            "mild_success": "A pleasant afternoon of sitting and gossip.",
            "success": "The likeness is lovely. You've never looked so calm, or so leafy.",
            "critical_success": "Visitors come from three counties to see it, and each one says you look wise.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "stress": "-M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+XS",
                "social": "-S",
            },
        },
        {
            "label": "Gently suggest he does a swan",
            "description": "Anything but your nose again.",
            "critical_failure": "He hears 'you're not worth a hedge' and does your nose again, larger.",
            "failure": "He does a swan with your face. It's worse.",
            "mild_failure": "He sulks for a day, then agrees.",
            "mild_success": "The swan is fine. Clive says it lacks feeling, but fine.",
            "success": "The swan is a triumph and he thanks you for your artistic eye.",
            "critical_success": "The swan wins outright and Clive gives you half the prize as 'creative director'.",
            "checks": {
                "intelligence": 1,
                "social": 1,
            },
            "effects": {
                "intelligence": "+S",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
    "once": True,
}
