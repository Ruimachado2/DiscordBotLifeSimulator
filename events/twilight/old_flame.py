# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   twilight_ex_for_tea [twilight/ex_for_tea.py]: go_and_make_peace, write_back_instead on a win (in 6 to 15 days), if its conditions hold
# --- End of story links ---

# One Last Word with the Ex
# Old age: the ex gets in touch. Making peace ticks off a bucket-list
# dream.

EVENT = {
    "id": "twilight_old_flame",
    "stages": ["senior"],
    "conditions": {"cast": {"ex": "met"}},
    "weight": 3,
    "once": True,
    "title": "A Letter from {ex}",
    "description": (
        "A letter arrives in handwriting you'd know anywhere. It's from {ex}. "
        '"We\'re both getting on," it says. "I\'d like to see you, once, '
        "before one of us can't.\" There's a café address and a date.\n\n"
        "You read it twice, standing up."
    ),
    "options": [
        {
            "label": "Go and make peace",
            "description": "Tea, cake and all that history.",
            "critical_success": "You talk for five hours. You laugh about the bad times and cry about the good ones. You leave as friends.",
            "success": "It's awkward for ten minutes, then it isn't. You part with a hug and a promise to write.",
            "mild_success": "You don't solve everything, but you agree the other one was at least half right. That's something.",
            "mild_failure": "You both mean well, but the old argument comes back before the cake does.",
            "failure": "{ex} still won't admit they were wrong about the caravan. You leave early.",
            "critical_failure": "The old argument erupts in the café. A waiter has to step between you. You're both banned.",
            "text_variants": [
                {
                    "conditions": {"partner": ["married", "dating"]},
                    "success": "It's awkward for ten minutes, then it isn't. You show a photo of {partner}, {ex} says they look patient, and you part with a hug.",
                    "critical_success": "You talk until the café shuts. {ex} says to tell {partner} they've done a wonderful job with you.",
                    "failure": "{ex} still won't admit they were wrong about the caravan. You go home early and tell {partner} all about it, twice.",
                },
            ],
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+L", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"ex": "+3"}, "flags": ["bucket_reunion"]},
            "failure_sets": {"cast": {"ex": "-1"}},
        },
        {
            "label": "Go and finally win the argument",
            "description": "You've rehearsed this in the bath. Often.",
            "critical_success": "{ex} listens, nods and says: 'You were right. I'm sorry.' You float home.",
            "success": "You say everything you've wanted to say. {ex} even agrees with some of it.",
            "mild_success": "You make your case. {ex} makes theirs. It's a draw, but you feel lighter.",
            "mild_failure": "You forget your best points the moment you sit down.",
            "failure": "{ex} wins the argument. Again. How do they keep doing that?",
            "critical_failure": "{ex} brought a folder of evidence. With tabs. You never stood a chance.",
            "checks": {"intelligence": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+M", "stress": "+S"},
            "failure_effects": {"happiness": "-S"},
            "failure_sets": {"cast": {"ex": "-1"}},
        },
        {
            "label": "Write back instead",
            "description": "Easier on paper.",
            "critical_success": "Your letter is the best thing you've ever written. {ex} writes back every week from then on.",
            "success": "You write a kind letter. {ex} replies with a photo of their dog. It's enough.",
            "mild_success": "You write a short, polite note. It doesn't say much, but it's not unkind.",
            "mild_failure": "You write six drafts and send the worst one by mistake.",
            "failure": "Your letter is misread as a declaration of war. {ex} replies in capitals.",
            "critical_failure": "The letter goes to the wrong address. A stranger replies, very confused and slightly in love with you.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+S"},
            "sets": {"cast": {"ex": "+1"}},
        },
        {
            "label": "Leave the past where it is",
            "description": "Bin the letter.",
            "critical_success": "You bin the letter and feel, surprisingly, perfectly at peace.",
            "success": "Some doors are closed for a reason. You have a nice day instead.",
            "mild_success": "You bin it, then fish it out, then bin it again. Done.",
            "mild_failure": "You keep wondering what they wanted to say.",
            "failure": "{ex} tells everyone you ignored them. It gets back to you through three people.",
            "critical_failure": "{ex} turns up at your door anyway. With a folder.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "failure_sets": {"cast": {"ex": "-1"}},
        },
    ],
}
