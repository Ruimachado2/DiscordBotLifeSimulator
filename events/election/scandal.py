# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   election_hustings [election/hustings.py]: any option (next day)
# Always books:
#   election_polling_day [election/polling_day.py]: any option (next day)
# --- End of story links ---

# Running for the Council, part five (after election_hustings): a scandal
# surfaces. Leaving it unhandled (the election_scandal flag) locks the best
# option on election_polling_day, which comes next.

EVENT = {
    "id": "election_scandal",
    "title": "Scandal!",
    "description": (
        "The night before polling day, the local paper runs its front page: "
        "'CANDIDATE'S SHOCKING PAST'. It turns out that eleven years ago you returned a "
        "library book four months late and paid the fine in buttons.\n\n"
        "The town is gripped. The goat has made no comment, which everyone agrees is "
        "very statesmanlike."
    ),
    "followup_only": True,
    "options": [
        {
            "label": "Admit it",
            "key": "own_it",
            "description": "Yes, it was buttons. They were good buttons.",
            "critical_success": "You hold up the original buttons at a press conference. The town finds it charming. 'BUTTON SCANDAL: VOTERS SAY IT'S FINE.'",
            "success": "You admit it, apologise to the library and the story dies by lunchtime. People like a bit of honesty.",
            "mild_success": "You admit it. Some people disapprove, but most have had a late library book themselves.",
            "mild_failure": "You admit it, but you also admit to the other late book, which nobody knew about. The story gets much bigger.",
            "failure": "You defend it so hard that it sounds like you'd do it again. The story runs for days.",
            "critical_failure": "You admit it, then add that the buttons were off the library's own coats. The paper prints a second edition.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["-election_scandal"]},
            "failure_sets": {"flags": ["election_scandal"]},
            "followup": {"event": "election_polling_day", "in_days": 1},
            "failure_followup": {"event": "election_polling_day", "in_days": 1},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "college_library_fine",
                            },
                        ],
                    },
                    "success": "You've faced librarians over a book about moss. A few buttons are nothing. You admit it, and the town is charmed.",
                    "mild_success": "You admit it calmly, though you keep glancing at the door for soft shoes.",
                    "failure": "You start to admit it, then mention 1994. Everyone wants to hear about that too.",
                },
            ],
        },
        {
            "label": "Deny everything",
            "conduct": "shifty",
            "description": "What library? What buttons? What book?",
            "critical_success": "You deny it so calmly that the paper prints an apology and a correction, and the librarian starts doubting her own records.",
            "success": "You deny it. Nobody can prove the buttons were yours. People soon forget the story.",
            "mild_success": "Your denial is shaky, but the paper moves on to a story about a big marrow.",
            "mild_failure": "The librarian produces the buttons, in a little bag, labelled with your name.",
            "failure": "The paper prints a photo of you handing over the buttons. Who takes a photo of that? Someone did.",
            "critical_failure": "You deny it on live radio, and the librarian rings in. With the buttons. You can hear them rattle.",
            "checks": {"intelligence": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": 20, "social": "-S"},
            "sets": {"flags": ["-election_scandal"]},
            "failure_sets": {"flags": ["election_scandal"]},
            "followup": {"event": "election_polling_day", "in_days": 1},
            "failure_followup": {"event": "election_polling_day", "in_days": 1},
        },
        {
            "label": "Blame the goat",
            "conduct": "shifty",
            "description": "It's eaten worse. Who's to say it didn't eat the book?",
            "critical_success": "Your idea catches on: the goat ate the book, you paid for its crime. The paper calls you 'a hero of the library'. The council is not amused.",
            "success": "Enough people believe the goat did it that the story turns on Councillor Bramble. The council goes quiet and cross.",
            "mild_success": "Some people believe it. The goat's supporters don't. The council writes you an unfriendly note.",
            "mild_failure": "Nobody buys it. A goat can't use a library card. Probably.",
            "failure": "The paper prints 'CANDIDATE BLAMES GOAT' next to a sad picture of the goat. The town is furious with you.",
            "critical_failure": "It turns out the goat has a library card, a spotless record and a reading list. You look awful.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "sets": {"flags": ["-election_scandal"], "rep": {"council": "-1"}},
            "failure_sets": {"flags": ["election_scandal"], "rep": {"council": "-1"}},
            "followup": {"event": "election_polling_day", "in_days": 1},
            "failure_followup": {"event": "election_polling_day", "in_days": 1},
        },
        {
            "label": "Have your backers vouch for you",
            "description": "Nobody argues with the people who endorsed you.",
            "conditions": {"flags": ["election_endorsed"]},
            "critical_success": "Your backers write to the paper together: 'We have all paid fines in buttons.' The scandal becomes a movement.",
            "success": "Your backers vouch for your good character, loudly and everywhere. The story dies.",
            "mild_success": "Your backers vouch for you, though one adds 'mostly'. Close enough.",
            "mild_failure": "Your backers vouch for you, but then say they'd 'need to see the buttons'.",
            "failure": "Your backers go strangely quiet. One of them is the librarian.",
            "critical_failure": "Your backers hold an emergency meeting and withdraw their support live on local radio. Then they put it back. Then withdraw it again. Chaos.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["-election_scandal"]},
            "failure_sets": {"flags": ["election_scandal"]},
            "followup": {"event": "election_polling_day", "in_days": 1},
            "failure_followup": {"event": "election_polling_day", "in_days": 1},
        },
    ],
}
