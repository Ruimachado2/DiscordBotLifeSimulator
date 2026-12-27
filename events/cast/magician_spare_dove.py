# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_magician_sofa [cast/magician_sofa.py]: give_him_the_sofa on a win (in 3 to 9 days)
# --- End of story links ---

# Maurice has gone home from the sofa and left somebody behind.

EVENT = {
    "id": "cast_magician_spare_dove",
    "title": "One Dove Left Behind",
    "conditions": {
        "cast": {
            "magician": "met",
        },
    },
    "after": {
        "event": "cast_magician_sofa",
        "option": "give_him_the_sofa",
        "outcome": "win",
        "in_days": [
            3,
            9,
        ],
    },
    "once": True,
    "description": "{magician} has gone, the sofa is yours again and there is a dove inside the cushion cover. It looks at you. It has no intention of leaving.\n\nRound its ankle is a label: PLEASE FEED, HE KNOWS A TRICK.",
    "options": [
        {
            "label": "Find out the trick",
            "description": "Say the magic word. Any magic word.",
            "critical_success": "The dove bows, vanishes up your sleeve and comes back with every coin you've ever lost down that sofa.",
            "success": "It plays dead, comes back to life and takes a curtain call. You applaud before you can help it.",
            "mild_success": "It turns round once. That seems to be the trick.",
            "mild_failure": "It waits until you lean in and then sneezes.",
            "failure": "The trick is making your keys disappear. It can't do the second half.",
            "critical_failure": "It turns one dove into nine. They all expect feeding, and one has had your lunch money.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
                "intelligence": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "critical_failure": "-XS",
            },
        },
        {
            "label": "Take him back to {magician}",
            "description": "A brisk walk with a hat box.",
            "critical_success": "{magician} is overjoyed. He'd given the bird up for lost, and insists on paying a finder's fee out of his hat.",
            "success": "He takes the dove, kisses it and puts it somewhere you'd rather not think about.",
            "mild_success": "He takes it, then you find it's beaten you home. He comes to collect it properly.",
            "mild_failure": "He's out. You carry a dove round town for two hours.",
            "failure": "The box was empty when you got there. It's in your coat.",
            "critical_failure": "The dove escapes into a shop and you're asked to pay for the display.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "fitness": "+S",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "sets": {
                "cast": {
                    "magician": "+2",
                },
            },
            "failure_sets": {
                "cast": {
                    "magician": "-1",
                },
            },
        },
        {
            "label": "Let him stay",
            "description": "Every home needs someone judgemental.",
            "critical_success": "He turns out to be the calmest company you've ever had. You've never slept so well.",
            "success": "You get on famously. He coos at exactly the right moments.",
            "mild_success": "He stays, mostly on your head.",
            "mild_failure": "He's up at five and wants you to know it.",
            "failure": "He redecorates the back of your chair, repeatedly.",
            "critical_failure": "He invites the others round. It's a very white, very loud week.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "stress": "-M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "failure_sets": {
                "cast": {
                    "magician": "-1",
                },
            },
        },
    ],
}
