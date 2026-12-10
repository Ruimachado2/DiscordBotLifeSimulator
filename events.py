# events.py
#
# Event fields
# ------------
# id, title, description, min_age, max_age, options: as before.
#
# conditions (optional): the character state needed for the event to
#     appear, e.g. {"happiness": {"max": 20}} or {"money": {"min": 60}}.
# weight (optional, default 1): how likely the event is to be picked
#     among the eligible ones. Crisis events use a higher weight so they
#     show up quickly once their conditions are met.
#
# Option fields
# -------------
# label, description, success, failure, effects: as before.
#
# conditions (optional): same format as above; the option is only offered
#     when the character meets it (e.g. you need friends to crash at one's
#     place). Every event keeps at least two unconditional options.
# checks (optional): which stats help or hurt the dice roll for this
#     option. 1 means a higher stat helps, -1 means a lower stat helps.
#     e.g. {"intelligence": 1, "stress": -1}

EVENTS = [
    {
        "id": "first_party",
        "min_age": 16,
        "max_age": 18,
        "title": "The Thursday Night Dilemma",
        "description": (
            "It's Monday morning. Your friend Alex tells you there's "
            "a huge party on Thursday. Your crush will be there.\n\n"
            "There's just one problem: you have an important "
            "mathematics exam on Friday."
        ),
        "options": [
            {
                "label": "Study all week",
                "description": "Forget the party. Your future matters.",
                "success": "You study hard and ace the mathematics exam!",
                "failure": "You study all week, but the exam is much harder than expected.",
                "checks": {"intelligence": 1, "stress": -1},
                "effects": {
                    "intelligence": 8,
                    "happiness": -5,
                    "stress": 5
                }
            },
            {
                "label": "Go to the party",
                "description": "You only live once!",
                "success": "You have an amazing night and get closer to your crush!",
                "failure": "The party is disappointing. You barely speak to your crush and regret not studying.",
                "checks": {"social": 1, "happiness": 1},
                "effects": {
                    "social": 8,
                    "happiness": 8,
                    "intelligence": -5,
                    "stress": 5
                }
            },
            {
                "label": "Study and go to the party",
                "description": "Try to balance both.",
                "success": "You manage to study and have an amazing time at the party!",
                "failure": "You don't study enough and arrive at the party exhausted.",
                "checks": {"intelligence": 1, "social": 1, "stress": -1},
                "effects": {
                    "intelligence": 4,
                    "social": 4,
                    "happiness": 3
                }
            },
            {
                "label": "Stay home playing games",
                "description": "Exams and romance can wait.",
                "success": "You have a relaxing evening and discover a new favorite game.",
                "failure": "You spend the entire week gaming and feel guilty about ignoring your responsibilities.",
                "checks": {"stress": -1},
                "effects": {
                    "happiness": 5,
                    "intelligence": -4,
                    "stress": -5
                }
            }
        ]
    },
    {
        "id": "summer_job",
        "min_age": 16,
        "max_age": 20,
        "title": "Your First Summer Job",
        "description": (
            "Summer is approaching. Your parents suggest getting a "
            "summer job to earn some money. You have several options."
        ),
        "options": [
            {
                "label": "Work at a restaurant",
                "description": "A busy job, but decent money.",
                "success": "Your hard work impresses the manager. You earn good money!",
                "failure": "The job is exhausting and your manager is difficult.",
                "checks": {"social": 1, "health": 1},
                "effects": {"money": 15, "social": 3, "stress": 5}
            },
            {
                "label": "Work at a supermarket",
                "description": "A stable and predictable job.",
                "success": "You become a reliable employee and save some money.",
                "failure": "The long shifts leave you exhausted.",
                "checks": {"health": 1},
                "effects": {"money": 10, "stress": 3}
            },
            {
                "label": "Start a small business",
                "description": "Take a risk and try something yourself.",
                "success": "Your little business becomes surprisingly popular!",
                "failure": "You lose some of your savings trying to make it work.",
                "conditions": {"money": {"min": 20}},
                "checks": {"intelligence": 1, "money": 1},
                "effects": {"money": 20, "intelligence": 5, "stress": 8}
            },
            {
                "label": "Enjoy your summer",
                "description": "Forget working. It's time to relax.",
                "success": "You have the summer of your life!",
                "failure": "Summer flies by and you regret not earning anything.",
                "checks": {"social": 1},
                "effects": {"happiness": 12, "money": -5}
            }
        ]
    },
    {
        "id": "university",
        "min_age": 18,
        "max_age": 25,
        "title": "The University Decision",
        "description": (
            "You've finished high school. Your future is uncertain. "
            "It's time to decide what comes next."
        ),
        "options": [
            {
                "label": "Go to university",
                "description": "Invest in your education.",
                "success": "You get accepted into your preferred university!",
                "failure": "You struggle with the admission process and feel uncertain.",
                "checks": {"intelligence": 1},
                "effects": {"intelligence": 12, "money": -10, "stress": 5}
            },
            {
                "label": "Get a full-time job",
                "description": "Start earning money immediately.",
                "success": "You find a great job with opportunities for growth.",
                "failure": "You struggle to find a job you actually enjoy.",
                "checks": {"social": 1, "intelligence": 1},
                "effects": {"money": 12, "intelligence": -2}
            },
            {
                "label": "Travel for a year",
                "description": "Explore the world before settling down.",
                "success": "You meet incredible people and discover new perspectives.",
                "failure": "You spend more money than expected and have to return early.",
                "conditions": {"money": {"min": 30}},
                "checks": {"money": 1, "social": 1},
                "effects": {"happiness": 15, "social": 8, "money": -15}
            },
            {
                "label": "Take a year off",
                "description": "Figure out what you really want.",
                "success": "You discover a passion that changes your plans.",
                "failure": "You spend most of the year feeling directionless.",
                "checks": {"happiness": 1},
                "effects": {"happiness": 5, "intelligence": 2}
            }
        ]
    },

    # -----------------------------------
    # STATE-DRIVEN EVENTS
    # These only appear when the character's stats reach extremes.
    # -----------------------------------

    {
        "id": "depression",
        "min_age": 16,
        "max_age": 100,
        "conditions": {"happiness": {"max": 20}},
        "weight": 4,
        "title": "The Grey Days",
        "description": (
            "For weeks now, everything has felt heavy. You struggle to "
            "get out of bed, things you used to love feel pointless, "
            "and you've stopped answering messages.\n\n"
            "Something has to change."
        ),
        "options": [
            {
                "label": "See a therapist",
                "description": "Get professional help. It isn't cheap.",
                "success": "Talking to someone helps. Slowly, the fog starts to lift.",
                "failure": "The first sessions are hard and you're not sure it's working yet.",
                "conditions": {"money": {"min": 15}},
                "checks": {"money": 1},
                "effects": {"happiness": 15, "stress": -10, "money": -8}
            },
            {
                "label": "Open up to a friend",
                "description": "Let someone close know what you're going through.",
                "success": "Your friend listens without judging. You feel much less alone.",
                "failure": "The conversation is awkward and you feel misunderstood.",
                "conditions": {"social": {"min": 30}},
                "checks": {"social": 1},
                "effects": {"happiness": 12, "social": 5, "stress": -5}
            },
            {
                "label": "Start a daily routine",
                "description": "Walks, regular sleep, small goals.",
                "success": "Small wins add up. You start to feel like yourself again.",
                "failure": "You manage a few days, then the routine falls apart.",
                "checks": {"health": 1, "stress": -1},
                "effects": {"happiness": 8, "health": 6, "stress": -5}
            },
            {
                "label": "Push through alone",
                "description": "Keep your head down and hope it passes.",
                "success": "It takes time, but the worst of it eventually passes.",
                "failure": "Bottling it up only makes everything feel worse.",
                "checks": {"stress": -1, "health": 1},
                "effects": {"happiness": 5, "social": -5, "stress": 5}
            }
        ]
    },
    {
        "id": "eviction",
        "min_age": 16,
        "max_age": 100,
        "conditions": {"money": {"max": 10}},
        "weight": 5,
        "title": "Eviction Notice",
        "description": (
            "A letter is taped to your door. You're months behind on "
            "rent and the landlord has had enough: you have two weeks "
            "to pay up or get out."
        ),
        "options": [
            {
                "label": "Ask family for help",
                "description": "Swallow your pride and call home.",
                "success": "Your family covers the rent, with a long talk about budgeting.",
                "failure": "They help a little, but it isn't enough and things get tense.",
                "conditions": {"social": {"min": 25}},
                "checks": {"social": 1},
                "effects": {"money": 15, "happiness": -3, "stress": -8}
            },
            {
                "label": "Move in with a friend",
                "description": "A couch is better than the street.",
                "success": "Your friend welcomes you in. It's cramped but you're safe.",
                "failure": "Living together strains the friendship.",
                "conditions": {"social": {"min": 40}},
                "checks": {"social": 1, "stress": -1},
                "effects": {"money": 8, "social": 3, "happiness": -2, "stress": -5}
            },
            {
                "label": "Take any job you can find",
                "description": "Double shifts, whatever pays.",
                "success": "You land extra shifts and scrape together the rent just in time.",
                "failure": "You work yourself to exhaustion and still come up short.",
                "checks": {"health": 1, "intelligence": 1},
                "effects": {"money": 15, "health": -5, "stress": 10}
            },
            {
                "label": "Sell your belongings",
                "description": "Console, bike, anything of value.",
                "success": "You raise enough to stay. It hurts, but it's just stuff.",
                "failure": "You get far less than you hoped and lose things you loved.",
                "checks": {"intelligence": 1},
                "effects": {"money": 10, "happiness": -8}
            },
            {
                "label": "Ignore it and hope for the best",
                "description": "Maybe the landlord is bluffing.",
                "success": "The landlord, distracted by other problems, gives you more time.",
                "failure": "You come home to find the locks changed and your things on the street.",
                "checks": {"social": 1},
                "effects": {"money": 3, "stress": -3, "happiness": 2}
            }
        ]
    },
    {
        "id": "burnout",
        "min_age": 16,
        "max_age": 100,
        "conditions": {"stress": {"min": 80}},
        "weight": 4,
        "title": "Running on Empty",
        "description": (
            "You can't remember the last time you had a proper night's "
            "sleep. Your hands shake, your head pounds, and you snapped "
            "at someone who didn't deserve it.\n\n"
            "Your body is telling you something."
        ),
        "options": [
            {
                "label": "Take a real break",
                "description": "Cancel everything for a week.",
                "success": "You rest properly for the first time in ages and come back recharged.",
                "failure": "You can't stop worrying about everything you're missing.",
                "checks": {"money": 1, "happiness": 1},
                "effects": {"stress": -20, "happiness": 6, "money": -5}
            },
            {
                "label": "Exercise it out",
                "description": "Go for runs and hit the gym.",
                "success": "Moving your body clears your head. You sleep better.",
                "failure": "You push too hard and end up sore and injured.",
                "checks": {"health": 1},
                "effects": {"stress": -12, "health": 8}
            },
            {
                "label": "Spend time with friends",
                "description": "Laugh, talk, forget about it for a while.",
                "success": "A night of laughing with friends reminds you what matters.",
                "failure": "You're too drained to enjoy it and leave early.",
                "conditions": {"social": {"min": 30}},
                "checks": {"social": 1},
                "effects": {"stress": -12, "happiness": 8, "social": 4}
            },
            {
                "label": "Power through",
                "description": "Coffee and willpower. It'll be fine.",
                "success": "Somehow, you make it through the crunch.",
                "failure": "You collapse from exhaustion and end up seeing a doctor.",
                "checks": {"health": 1, "intelligence": 1},
                "effects": {"money": 8, "intelligence": 3, "health": -8, "stress": 5}
            }
        ]
    }
]


def get_event(event_id):
    return next((e for e in EVENTS if e["id"] == event_id), None)
