# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   zombie_runaway_hand [zombie/runaway_hand.py]: let_it_go_and_live_its_life (in 5 to 14 days)
# --- End of story links ---

# Days after letting the runaway hand go: it writes home.

EVENT = {
    "id": "zombie_hand_postcard",
    "forms": ["zombie", "human"],
    "once": True,
    "after": {
        "event": "zombie_runaway_hand",
        "option": "let_it_go_and_live_its_life",
        "in_days": [5, 14],
    },
    "title": "A Postcard from Your Hand",
    "description": "A postcard of a seaside pier drops through the door. It's in your old handwriting. 'Having a lovely time,' it says. 'Back Saturday. Bringing someone.'",
    "options": [
        {
            "label": "Make up the spare room",
            "description": "Two tiny beds. Well, one matchbox each.",
            "critical_success": "The hand brings a charming left foot. They do all your washing up and leave a tip.",
            "success": "A lovely weekend. The hand shows you its holiday snaps, mostly of itself.",
            "mild_success": "They're pleasant guests, though they drum on everything.",
            "mild_failure": "The someone is a second hand. They argue all night, silently.",
            "failure": "They bring the whole gang from the pier. Your door gets graffitied.",
            "critical_failure": "The hand has come back for the rest of the arm.",
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+XS"},
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Ask it to pay back rent",
            "description": "It lived on you for years.",
            "critical_success": "It hands over a sock full of winnings from the arcade. It was always the lucky one.",
            "success": "It pays up in pier tokens and two pound coins.",
            "mild_success": "It offers to do a little dusting instead.",
            "mild_failure": "It makes a gesture you didn't know you knew.",
            "failure": "It steals your bus pass again on the way out.",
            "critical_failure": "It takes you to court. It has excellent handwriting.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+M"},
            "failure_effects": {"money": "-S"},
        },
        {
            "label": "Shake hands with it",
            "description": "As equals.",
            "critical_success": "A long, warm, firm shake. You both understand. It leaves you a stick of rock with your name through it.",
            "success": "A polite shake. No hard feelings on either side.",
            "mild_success": "A slightly limp one. It's been a long journey.",
            "mild_failure": "It goes for a high five and you miss.",
            "failure": "It won't let go for two days.",
            "critical_failure": "It shakes, you shake, and something else comes off.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
        },
        {
            "label": "Pretend you've moved",
            "conduct": "selfish",
            "description": "Lights off, curtains shut.",
            "critical_success": "It leaves a box of fudge on the step with 'No hard feelings' written very neatly.",
            "success": "It knocks, waits and scuttles back to the seaside. Peace.",
            "mild_success": "It waits till Monday.",
            "mild_failure": "It comes in through the cat flap. It knows the way.",
            "failure": "It finds the spare key, having hidden it itself.",
            "critical_failure": "It tells the police you've gone missing.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+XS"},
        },
    ],
}
