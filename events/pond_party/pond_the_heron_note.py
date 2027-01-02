# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   pond_the_campaign [pond_party/pond_the_campaign.py]: any option (in 1 to 2 days)
# May book:
#   pond_the_hustings [pond_party/pond_the_hustings.py]: any option except have_nothing_more_to_do_with_it (in 1 to 2 days), if its conditions hold
# --- End of story links ---

# Part four: the plot. Somebody has invited the heron to the hustings.

EVENT = {
    "id": "pond_the_heron_note",
    "title": "Bring Your Own Beak",
    "description": "You find it wedged under your stone: a damp note that was never meant for you.\n\n'Dear Heron,' it says. 'Election speeches. Saturday. The shallow end will be crowded. Do drop in.' Herons eat frogs. The name at the bottom has washed away. Somebody in this election would rather half the voters stayed at home.",
    "faction": "frogs",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "after": [{"event": "pond_the_campaign", "in_days": [1, 2]}],
    "conditions": {"form": "human"},
    "options": [
        {
            "label": "Go and see the heron",
            "key": "go_and_see_the_heron",
            "description": "Tell it not to come.",
            "checks": {"social": 1, "health": 1},
            "effects": {"happiness": "+M", "fitness": "+XS"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "sets": {"flags": ["pond_heron_sorted"]},
            "critical_success": "You take a tin of sardines and a firm manner. The heron accepts both, gives its word and also a feather.",
            "success": "You explain that Saturday's off. The heron considers this for an hour on one leg, and agrees.",
            "mild_success": "The heron agrees to come late and not to eat anybody important. You'll take it.",
            "mild_failure": "The heron listens politely and doesn't say yes or no. It looks at its diary, if it has one.",
            "failure": "The heron stares at you until you forget why you came. You leave backwards.",
            "critical_failure": "You mention the speeches before you know what it knows. The heron hadn't had the note. It knows now.",
        },
        {
            "label": "Read the note out to the pond",
            "key": "read_the_note_out_to_the_pond",
            "description": "In a clear voice. Twice.",
            "conduct": "honest",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"social": "-M"},
            "text_variants": [
                {
                    "conditions": {"flags": ["pond_puddock"]},
                    "success": "Mrs Puddock's own clerk turns very pale. There's uproar, then a vote to tell the heron not to come, suggested by Mrs Puddock.",
                },
                {
                    "conditions": {"flags": ["pond_bellows"]},
                    "success": "Bellows's own cousin turns very pale. There's uproar, then a vote to tell the heron not to come, which Bellows says was his idea.",
                },
                {
                    "conditions": {"flags": ["pond_teller"]},
                    "success": "It turns out both sides had invited it, without telling each other. There's uproar, then a vote to tell the heron not to come.",
                },
            ],
            "sets": {"flags": ["pond_heron_sorted"]},
            "critical_success": "A clerk admits it at once, crying. The invitation is taken back, and the pond says it has never seen anything so honest.",
            "success": "There's uproar, then a vote to tell the heron not to come. It's the first thing they've all agreed on in years.",
            "mild_success": "After a lot of shouting, somebody is sent to tell the heron it's been cancelled. They think.",
            "mild_failure": "Each side says the other wrote it. They decide to talk about the heron's invitation later.",
            "failure": "They decide you wrote it. The invitation stands while they discuss you.",
            "critical_failure": "You read it so dramatically that the pond scatters, and the note goes to the bottom with the evidence.",
        },
        {
            "label": "Put it in your pocket",
            "description": "It might come in handy.",
            "conduct": "shifty",
            "checks": {"stress": -1},
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "choice_sets": {"flags": ["pond_secret"]},
            "critical_success": "You keep quiet so well that nobody guesses you've got it. You feel like a clever, sneaky politician.",
            "success": "Into the pocket it goes. You practise looking like somebody who knows nothing.",
            "mild_success": "You pocket it. It's damp, and so are you, but it's safe.",
            "mild_failure": "You pocket it and then keep patting the pocket. A newt notices.",
            "failure": "You can't sleep for thinking about the shallow end. The note's still in your pocket.",
            "critical_failure": "The note comes apart and you save the middle bit, which you hope is enough.",
        },
        {
            "label": "Have nothing more to do with it",
            "description": "This has got above your wellies.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "choice_sets": {
                "flags": [
                    "-pond_puddock",
                    "-pond_bellows",
                    "-pond_teller",
                    "-pond_popular",
                    "-pond_flies",
                    "-pond_heron_sorted",
                    "-pond_secret",
                    "-pond_won",
                ],
            },
            "critical_success": "You leave your job with a letter written on a leaf. It's so polite that they put it in a frame, and you walk away free.",
            "success": "You give the note to the frog king, who sits on it, and you go home. That's the end of your part.",
            "mild_success": "You slip away, leaving the note with the clerk. It's their pond.",
            "mild_failure": "You walk out. The clerk calls after you all the way down the path. You don't turn round.",
            "failure": "You leave. The word 'deserter' is croaked at your window for a while, then stops.",
            "critical_failure": "You storm off, straight into the reeds, and have to be shown the way out. You don't go back.",
        },
    ],
}
