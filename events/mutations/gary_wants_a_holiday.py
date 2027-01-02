# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   mutation_gary_new_friends [mutations/gary_new_friends.py]: cancel_it_and_argue on high failure (in 1 to 4 days), if its conditions hold
# --- End of story links ---

# Only for a character with a second head.

EVENT = {
    "id": "mutation_gary_wants_a_holiday",
    "title": "Gary Wants a Holiday",
    "description": (
        "Your second head, Gary, has been sulking for days. This morning he finally said it: he wants a holiday. A proper one. Somewhere hot.\n\nHe has already booked it. On your bank card."
    ),
    "conditions": {"flags": ["mut_second_head"]},
    "weight": 3,
    "options": [
        {
            "text_variants": [
                {
                    "conditions": {"experiences": ["travelled"]},
                    "success": "You've done your travelling, so you know to pack two hats and two sun creams. Gary is deeply impressed.",
                    "failure": "All your travelling never covered sharing a neck pillow. You sulk in two directions all week.",
                }
            ],
            "label": "Go on Gary's holiday",
            "description": "Two heads, one sunbed.",
            "critical_success": "It's the best holiday of your life. Gary is a delight abroad, charms the waiters and even learns Spanish. You come back closer than ever.",
            "success": "Sun, sea and only a few arguments about the sun cream. You both come home relaxed and slightly pink.",
            "mild_success": "It's nice, though Gary insisted on the window seat. Both of them.",
            "mild_failure": "Gary gets sunburnt and complains about it in your ear for a week.",
            "failure": "Gary and you can't agree on anything. You spend the holiday sulking in two different directions.",
            "critical_failure": "Gary gets you both banned from the resort for 'starting a conga line in the restaurant'. The conga line was very long, and the resort keeps your deposit and charges for the damage.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+L", "stress": "-L", "money": "-M"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": -200},
        },
        {
            "label": "Cancel it and argue",
            "description": "Your card, your rules.",
            "critical_success": "You win the argument with a speech so moving that Gary apologises and cooks you dinner. Well, tells you how to cook it.",
            "success": "You cancel the holiday. Gary sulks for a day, then forgets about it. Mostly.",
            "mild_success": "You cancel it, but Gary hums a holiday song under his breath for a week.",
            "mild_failure": "The argument goes on all night. Neither of you sleeps. Neither of you can leave.",
            "failure": "Gary refuses to speak to you and talks only to strangers, about you.",
            "critical_failure": "Gary rebooks the holiday at three in the morning while you're asleep. First class, on your card.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "money": "-S"},
            "money_lost": {"critical_failure": -180},
        },
        {
            "label": "Send Gary to therapy",
            "description": "He has a lot of problems to talk about.",
            "critical_success": "The therapist is brilliant. Gary opens up, apologises for everything and becomes a calm, supportive head. Life is so much easier.",
            "success": "Gary enjoys therapy a lot. He talks for the whole hour. You learn things about yourself too.",
            "mild_success": "Therapy, which is talking to an expert about your problems, helps a bit. Gary now says 'I feel' before every complaint.",
            "mild_failure": "Gary spends the whole session talking about you. The therapist starts taking notes on you instead.",
            "failure": "The therapist asks which of you is paying. It turns into a fight in the waiting room.",
            "critical_failure": "Gary gets the therapist to agree that the holiday is 'essential self-care'. It's booked again.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
