# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   home_odd_sock_rebellion [home_life/odd_sock_rebellion.py]: negotiate_with_the_socks on a big win (in 7 to 10 days)
# --- End of story links ---

# The socks' one glorious week runs out.

EVENT = {
    "id": "home_sock_treaty",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Treaty Expires",
    "after": {
        "event": "home_odd_sock_rebellion",
        "option": "negotiate_with_the_socks",
        "outcome": "big_win",
        "in_days": [7, 10],
    },
    "description": "The treaty you signed with the socks was good for one glorious week. The week is up. A single grey sock is sitting on your pillow with the bin bag in its mouth, or the place a mouth would be.",
    "options": [
        {
            "label": "Renew it",
            "description": "Same terms, new biro.",
            "critical_success": "They sign for life, and throw in a pair you lost as a child.",
            "success": "Renewed. Everything matches again.",
            "mild_success": "Renewed for weekdays only.",
            "mild_failure": "They want a drawer each.",
            "failure": "The talks collapse over the matter of the tumble dryer.",
            "critical_failure": "They leave, and they don't come back.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Offer a clause about holes",
            "description": "You mend them if they stay.",
            "critical_success": "Your darning is so fine that socks arrive from other houses to join, bringing loose change.",
            "success": "They're moved by the offer and pair up at once.",
            "mild_success": "You mend three. The rest stare at you while they wait their turn.",
            "mild_failure": "You sew one shut.",
            "failure": "You stab your thumb and they think you are attacking them.",
            "critical_failure": "You sew your sleeve to the treaty.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "money_gained": {"critical_success": "+XS"},
        },
        {
            "label": "Let it end",
            "key": "let_it_lapse",
            "description": "Bare ankles fear nothing.",
            "critical_success": "You take to sandals and have never felt freer.",
            "success": "The socks make their own arrangements. So do you.",
            "mild_success": "Your feet are a bit cold.",
            "mild_failure": "You wear one tea-cosy and one sock all day.",
            "failure": "They hide every left shoe in protest.",
            "critical_failure": "They declare independence and take the drawer.",
            "difficulty": "easy",
            "effects": {"stress": "-S"},
        },
    ],
}
