# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   giant_snail_high_street [giant_snail/high_street.py]: lure_it_out_with_lettuce on a loss (next day)
# May book:
#   giant_snail_thank_you [giant_snail/thank_you.py]: make_friends_with_it on a win (in 5 to 10 days)
# --- End of story links ---

# It followed you home, and now it fills the front garden.

EVENT = {
    "id": "giant_snail_front_garden",
    "title": "It Fills the Front Garden",
    "once": True,
    "after": {
        "event": "giant_snail_high_street",
        "option": "lure_it_out_with_lettuce",
        "outcome": "loss",
        "in_days": 1,
    },
    "description": "You draw the curtains and there's shell. The snail has settled in the front garden, all of it, and there's an eye at the upstairs window wishing you good morning.",
    "options": [
        {
            "label": "Make friends with it",
            "description": "Better to be friends. Bring it a bucket of tea.",
            "critical_success": "You get on really well. It mows the lawn by eating it and keeps the rain off the door.",
            "success": "It turns out to be excellent company. It stays a while, and nobody dares post you junk mail.",
            "mild_success": "You're friends, more or less. It still won't let you use the front door.",
            "mild_failure": "It likes you so much that it invites its relations. They're small. There are lots.",
            "failure": "Its relations arrive, and they're hungry.",
            "critical_failure": "Its relations arrive by the thousand, and one of them has found the kitchen.",
            "conduct": "kind",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "failure_sets": {"flags": ["disaster_snails"]},
        },
        {
            "label": "Tell it to go away",
            "key": "tell_it_to_clear_off",
            "description": "This is your garden.",
            "critical_success": "It's so impressed by your firmness that it leaves at once and weeds on the way out.",
            "success": "It goes, with dignity, and takes only the hedge.",
            "mild_success": "It goes as far as next door's side of the path. That'll do.",
            "mild_failure": "It doesn't move. The two of you aren't speaking.",
            "failure": "It turns round, so its bottom is at your window. This is a fight now.",
            "critical_failure": "It goes through the fence, the shed and Mr Pemberton's prize flower bed, and the bill comes to you.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "money_lost": {"critical_failure": -200},
            "standing": {"critical_failure": {"neighbours": "-2"}},
        },
        {
            "label": "Charge people to see it",
            "description": "A pound a look. Two with a stroke.",
            "critical_success": "Coaches come. You sell snail tea towels. It adores the attention, then retires to the countryside.",
            "success": "A tidy queue, a tidy sum, and it leaves when it gets bored of being looked at.",
            "mild_success": "You make a bit before it wanders off.",
            "mild_failure": "It hides in its shell all day. People want their money back.",
            "failure": "It hides, the people queuing get angry and you pay them back out of your own pocket.",
            "critical_failure": "It sneezes on the front of the queue. You pay for eleven coats.",
            "conduct": "shifty",
            "checks": {"intelligence": 1},
            "effects": {"money": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
        },
    ],
}
