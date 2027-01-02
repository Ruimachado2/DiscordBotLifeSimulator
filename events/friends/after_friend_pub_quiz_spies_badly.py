# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   friend_pub_quiz_spies [friends/pub_quiz_spies.py]: buy_them_a_round on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows friend_pub_quiz_spies, when "buy_them_a_round" went badly.

EVENT = {
    "id": "after_friend_pub_quiz_spies_badly",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "friend_pub_quiz_spies",
        "option": "buy_them_a_round",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "A Job Offer, Probably",
    "description": "You bought the Retired Gentlemen a drink and they still beat you. Now a beer mat has been slipped under your door: **'We could use a generous one. Park bench, noon. Bring nothing.'**",
    "options": [
        {
            "label": "Go to the bench",
            "description": "Curiosity wins.",
            "critical_success": "You are made an honorary member over sandwiches and taught to read upside down.",
            "success": "A pleasant hour of unlikely stories and one useful trick.",
            "mild_success": "They feed the ducks and say very little.",
            "mild_failure": "It was a test, and you brought a bag.",
            "failure": "You talk to the wrong old man for forty minutes.",
            "critical_failure": "They leave you to pay their bill, which has not been paid since the spring.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": -150},
        },
        {
            "label": "Send a decoy",
            "description": "Put your hat on a shop model and send that.",
            "critical_success": "They're so impressed by your spy skills that they agree to play you again, and you win the prize of meat.",
            "success": "They salute the shop model. You have earned their respect.",
            "mild_success": "They see through it but enjoy the effort.",
            "mild_failure": "They take your hat.",
            "failure": "The shop model blows over and hits a jogger.",
            "critical_failure": "The shop wants its model back, and you pay for its missing arm.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": 15, "social": "-XS"},
            "checks": {"intelligence": 1},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Burn the beer mat",
            "description": "You were never here.",
            "critical_success": "You sleep soundly, and a crate of crisps arrives marked 'wise choice'.",
            "success": "Nothing more happens. Lovely.",
            "mild_success": "You feel watched for an afternoon.",
            "mild_failure": "A man reads a newspaper outside for two days.",
            "failure": "Every bin lid on your street is moved an inch.",
            "critical_failure": "They ring at 3am to say nothing, in turns, for a week.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
