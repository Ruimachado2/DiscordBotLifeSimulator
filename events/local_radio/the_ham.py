# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   radio_roadshow [local_radio/roadshow.py]: enter_guess_the_weight_of_the_ham on a win (in 1 to 4 days)
# May book:
#   radio_empty_dishes [local_radio/empty_dishes.py]: feed_the_whole_street on a win (in 2 to 8 days)
# --- End of story links ---

# What To Do With A Ham

EVENT = {
    "id": "radio_the_ham",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "once": True,
    "title": "The Ham Is Still Here",
    "description": "The ham you won at the Puddle FM Roadshow is too big for the fridge and has started to feel like a member of the household.",
    "followup_only": True,
    "after": {
        "event": "radio_roadshow",
        "option": "enter_guess_the_weight_of_the_ham",
        "outcome": "win",
        "in_days": [1, 4],
    },
    "options": [
        {
            "label": "Feed the whole street",
            "description": "Ham for all.",
            "critical_success": "The best street supper anyone can remember. The neighbours raise their mustard to you.",
            "success": "Sandwiches to every door. You are extremely popular until the weekend.",
            "mild_success": "Most of the street takes some. One household sends it back.",
            "mild_failure": "You run out of bread halfway along.",
            "failure": "You leave it on the table too long and the dogs of three houses arrive.",
            "critical_failure": "The whole street gets a bad stomach and knows who to blame.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"rep": {"neighbours": "+1"}},
        },
        {
            "label": "Eat it yourself, patiently",
            "description": "A project.",
            "critical_success": "Nine days of perfect suppers and not a moment's regret.",
            "success": "Ham for breakfast, ham for tea. You feel solid and content.",
            "mild_success": "A lot of ham. Still good, mostly.",
            "mild_failure": "By day five you can't look at it.",
            "failure": "You and the ham are no longer friends.",
            "critical_failure": "You keep at it patiently, right down to the last slice, which had turned green some days before. The ham wins.",
            "deadly": "Finished the whole radio station ham, well past its date",
            "effects": {"health": "+XS", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Raffle it back to the town",
            "description": "Let someone else carry it.",
            "critical_success": "Ticket sales are astonishing. The new winner cries and you keep the takings.",
            "success": "A quick little raffle and a nice sum of money.",
            "mild_success": "You sell a few tickets, mostly to the person who wins.",
            "mild_failure": "You win your own raffle.",
            "failure": "Nobody buys a ticket. The ham looks at you.",
            "critical_failure": "The winner brings it back and asks for their money.",
            "checks": {"social": 1},
            "effects": {"money": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
