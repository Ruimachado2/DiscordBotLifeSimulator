# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   ghost_old_habits [ghost/old_habits.py]: any option except write_none_and_stay_dead_a_while on a win (in 4 to 12 days), if its conditions hold
# --- End of story links ---

# The way out: the application to be put back is reviewed.

EVENT = {
    "id": "ghost_put_back",
    "title": "Your Application Has Been Reviewed",
    "forms": ["ghost"],
    "weight": 1,
    "weight_grows": 8,
    "description": "A letter drops through the ceiling. Your application to be put back among the living has been checked, and there's a problem: the box marked 'unfinished business' has been left blank.\n\nNobody may return without finishing some. It needn't be big, says the letter. In fact, please keep it small.",
    "options": [
        {
            "label": "Return the library book",
            "description": "Three weeks late. You've felt bad about it.",
            "critical_success": "The book floats in and shelves itself in the right place. You're human again before the applause, which is one librarian, clapping quietly.",
            "success": "It slides into the slot with a thump. So do you, into your body. You're alive, and there's no fine.",
            "mild_success": "You blow it down the road a page at a time. It goes in the returns slot, damp, and you wake up human.",
            "mild_failure": "You nudge the book as far as the doormat. It's a start, but the form doesn't have a box for starts.",
            "failure": "Your hands go straight through it all afternoon. The librarian watches a book twitch and says nothing.",
            "critical_failure": "You drop it through the library floor, into the boiler. The business is now less finished than before.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+L", "health": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"form": "human"},
        },
        {
            "label": "Finish that argument",
            "description": "You thought of the perfect reply in the shower, years ago.",
            "critical_success": "They wake, apologise to the empty room and write it all down. You're human again, and it was in writing.",
            "success": "You whisper it at midnight. They sit straight up in bed and say, 'Oh, that's GOOD.' You're alive again and very annoying about it.",
            "mild_success": "They feel a chill and say, 'Fine, you were right.' It'll do. You're human by teatime.",
            "mild_failure": "You write it on the bathroom mirror, but they clean the mirror.",
            "failure": "They can't hear you. You shout it eleven times. The dog leaves the room.",
            "critical_failure": "You give the perfect reply at the wrong house. A stranger is very upset.",
            "checks": {"social": 1},
            "effects": {"happiness": "+XL", "stress": "-S"},
            "failure_effects": {"happiness": -15},
            "difficulty": "hard",
            "sets": {"form": "human"},
        },
        {
            "label": "Water the houseplant",
            "description": "You always said you'd do it.",
            "critical_success": "The plant flowers on the spot, which it has never done. You're human, and you're a gardener.",
            "success": "It drinks the lot. You feel something heavy lift, and then something heavy arrive: it's you, alive, in slippers.",
            "mild_success": "Three drops land. The plant lifts a leaf happily, and your application is stamped 'just about'. You're human.",
            "mild_failure": "You only manage a tiny spray of mist. The plant looks at you as if to say, 'Is that it?'",
            "failure": "The plant turns out to be plastic. It has been a wasted afternoon, and possibly a wasted decade.",
            "critical_failure": "You float through the watering can and it tips over the electric plugs. The plant stays dry, and you don't find it funny.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "difficulty": "easy",
            "sets": {"form": "human"},
        },
        {
            "label": "Write 'none' and stay dead a while",
            "description": "No travelling to work.",
            "critical_success": "They send a certificate for 'the tidiest conscience in the district'. You hang it on nothing, and it stays up.",
            "success": "They tick a box. You spend a peaceful day as a draught.",
            "mild_success": "They note your answer. It's a quiet night. You float about in it.",
            "mild_failure": "You send it off and spend the evening remembering all the business you haven't finished.",
            "failure": "The letter comes back marked 'EVERYBODY SAYS THAT'.",
            "critical_failure": "'None' is taken as a complaint. You're visited by an inspector, who sits in your chair for a week and sighs.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
