# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_work_leaving_do_card [work/after_work_leaving_do_card.py]: write_something_heartfelt on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Leaving Card

EVENT = {
    "id": "work_leaving_do_card",
    "stages": ["young_adult", "adult"],
    "conditions": {"flags": ["has_job"]},
    "title": "The Leaving Card",
    "description": (
        "Maureen from accounts is leaving after thirty-one years. There's a leaving party on Friday, a cake shaped like a spreadsheet and a card that has been passed round the office for a week. It has reached you. The only space left is a tiny corner by the fold.\n\nEveryone is waiting. Maureen is, awkwardly, in the room."
    ),
    "options": [
        {
            "label": "Write something heartfelt",
            "description": "Say what she actually meant to you.",
            "critical_success": "Your message is so touching Maureen reads it aloud and the whole room gets a bit teary. She hugs you and gives you her stapler.",
            "success": "Maureen reads your note and wipes away a tear. A few colleagues ask how you managed to say it so well.",
            "mild_success": "It's a fine little note. It says 'good luck' with a lot of feeling and some very small handwriting.",
            "mild_failure": "You run out of space halfway through a sentence and the last words go round the side of the card, like a rushed goodbye.",
            "failure": "You write 'Thanks for everything, Marion'. Her name is Maureen. The card is already in her hand.",
            "critical_failure": "You write something so warm and personal that she reads it aloud, then realises it was meant for someone else's card. Nobody speaks.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "work_longest_notice_period",
                            },
                        ],
                    },
                    "success": "You know how long leaving can take. Maureen reads your note, wipes away a tear and says you understand.",
                    "mild_success": "You write from the heart about notice periods. It's a bit long, but she likes it.",
                    "failure": "You write a whole page about your own three-month notice. It's her card.",
                },
            ],
        },
        {
            "label": "Draw a small cartoon",
            "description": "Maureen as a superhero, with a calculator.",
            "critical_success": "The drawing is so good it gets framed and hung next to the tea point. Three people ask you to do their cards, and one asks you to do a mural.",
            "success": "Maureen laughs out loud at the cape, the calculator and the tiny heroic spreadsheet. A hit.",
            "mild_success": "It's a quirky drawing. Maureen says 'oh, how interesting', which is a compliment.",
            "mild_failure": "Maureen looks a bit like a potato in your cartoon. She is gracious about it.",
            "failure": "The pen leaks across the card and Maureen, now an inky blob, becomes 'a mysterious stain'.",
            "critical_failure": "You draw on the front, where everyone else has signed. You have drawn over twelve people's best wishes with a large, confident cat.",
            "checks": {"happiness": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Quietly sign your name and pass it on",
            "description": "Short, safe, done.",
            "critical_success": "Your tidy 'Best wishes' makes the whole card look neat and professional. Maureen says yours is her favourite, for reasons she doesn't explain.",
            "success": "A simple signature, a small smile, and the card moves on. Nobody is offended, and you're safe.",
            "mild_success": "It's perfectly fine. Nobody remembers your message but nobody is cross either.",
            "mild_failure": "Somebody tuts at how short it is, but you can't tell who.",
            "failure": "Your signature smudges the nice message above it. You try to fix it and make it worse.",
            "critical_failure": "You pass it on without noticing that you've signed in Derek's space, and Derek's feelings are hurt for a week.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S", "social": "-XS"},
        },
        {
            "label": "Collect money for a present",
            "key": "chip_in_for_a_better_present",
            "description": "A card is nice, but a voucher is nicer.",
            "critical_success": "Your idea is a hit. Maureen gets a spa voucher and a lovely plant, and the office declares you the unofficial party planner.",
            "success": "You gather a nice collection and Maureen gets a good gift. She says it's the nicest leaving present she's had.",
            "mild_success": "You collect enough for a decent voucher. It's a bit messy, but it works.",
            "mild_failure": "The collection comes in short, so you top it up from your own pocket and say nothing.",
            "failure": "The voucher is for a shop that closed last year. Maureen takes it graciously and then frowns at the logo.",
            "critical_failure": "The money goes missing from the collection tin, and everyone gives you a long, searching look.",
            "checks": {"social": 1, "money": 1},
            "effects": {"money": "-S", "social": "+M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
