# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   friend_pub_quiz_spies [friends/pub_quiz_spies.py]: buy_them_a_round on a win (in 2 to 8 days)
# May book:
#   then_friend_pub_quiz_spies [friends/then_friend_pub_quiz_spies.py]: eat_the_beer_mat on a win (in 2 to 8 days)
# --- End of story links ---

# Follows friend_pub_quiz_spies, when "buy_them_a_round" went well.

EVENT = {
    "id": "after_friend_pub_quiz_spies",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "friend_pub_quiz_spies",
        "option": "buy_them_a_round",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Coaster in Lemon Juice",
    "description": "You bought the Retired Gentlemen a drink at the quiz final and got on very well. Today a beer mat arrives, and when you warm it up, **a secret invitation** appears in lemon juice.",
    "options": [
        {
            "label": "Go to the meeting",
            "description": "Wear something that won't get you noticed.",
            "critical_success": "They make you an honorary Gentleman and teach you to read upside down.",
            "success": "A lovely evening of dominoes and stories with all the names beeped out.",
            "mild_success": "A nice time, though they change the subject every time you ask anything.",
            "mild_failure": "You go to the wrong bench and spend an hour being mysterious at a stranger.",
            "failure": "They test you with a password. You guess 'password'.",
            "critical_failure": "You follow a man in a moustache for two miles. He is just a man with a moustache.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": 15},
            "checks": {"social": 1},
        },
        {
            "label": "Reply in code",
            "description": "Invisible ink works both ways.",
            "critical_success": "Your coded reply is so good that they send back a standing ovation, also in code.",
            "success": "They understand you perfectly and send back a thumbs-up using flags.",
            "mild_success": "They understand most of it, but they think you want to buy a kettle.",
            "mild_failure": "Your code is so strong that nobody can crack it, including you.",
            "failure": "You scorch the beer mat trying to check your own message.",
            "critical_failure": "Your message somehow reaches the local paper, and the Gentlemen are deeply hurt.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 15},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Eat the beer mat",
            "description": "Get rid of the evidence.",
            "critical_success": "A Gentleman at the window sees, wipes away a tear and calls you a true professional.",
            "success": "Your secret is safe. You feel enormously dramatic.",
            "mild_success": "You manage one corner and hide the rest in a sock.",
            "mild_failure": "It tastes of old lemonade and you regret it for the evening.",
            "failure": "You chew for twenty minutes while someone knocks at the door.",
            "critical_failure": "It goes down the wrong way and you need a lot of back-slapping.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"health": -15},
        },
    ],
}
