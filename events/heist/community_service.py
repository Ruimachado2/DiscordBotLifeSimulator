# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   heist_the_alarm [heist/the_alarm.py]: any option on a loss (in 3 to 8 days)
#   heist_the_getaway [heist/the_getaway.py]: any option except put_it_back_with_an_anonymous_note on a loss (in 3 to 8 days)
# --- End of story links ---

# Follows getting caught, at the alarm or on the getaway: the parish council has its own idea of justice.

EVENT = {
    "id": "heist_community_service",
    "title": "Paying Your Debt to the Show",
    "description": "The parish council has ruled that anyone who tries to take the Golden Marrow must work to make up for it. You are handed a bright work vest reading REFORMED, a tin of polish, and a list. Mr Throgmorton will be watching from his deckchair. He has brought the whistle.",
    "stages": ["young_adult", "adult"],
    "once": True,
    "conditions": {"flags": ["heist_caught"]},
    "after": [
        {"event": "heist_the_alarm", "option": "run_for_it", "outcome": "loss", "in_days": [3, 8]},
        {
            "event": "heist_the_alarm",
            "option": "hide_in_the_giant_vegetable_tent",
            "outcome": "loss",
            "in_days": [3, 8],
        },
        {"event": "heist_the_alarm", "option": "blame_gary", "outcome": "loss", "in_days": [3, 8]},
        {
            "event": "heist_the_alarm",
            "option": "join_the_search_party_and_grab_the_marrow",
            "outcome": "loss",
            "in_days": [3, 8],
        },
        {
            "event": "heist_the_alarm",
            "option": "hand_yourself_in",
            "outcome": "loss",
            "in_days": [3, 8],
        },
        {
            "event": "heist_the_getaway",
            "option": "escape_on_gary_s_tractor",
            "outcome": "loss",
            "in_days": [3, 8],
        },
        {
            "event": "heist_the_getaway",
            "option": "sell_it_to_the_mysterious_collector",
            "outcome": "loss",
            "in_days": [3, 8],
        },
        {
            "event": "heist_the_getaway",
            "option": "smuggle_it_out_in_mavis_s_handbag",
            "outcome": "loss",
            "in_days": [3, 8],
        },
        {
            "event": "heist_the_getaway",
            "option": "take_the_lion_s_share",
            "outcome": "loss",
            "in_days": [3, 8],
        },
    ],
    "options": [
        {
            "label": "Polish the Golden Marrow",
            "description": "You wanted to get your hands on it. Here you are.",
            "critical_success": "You polish it so beautifully that the committee weeps, and Mr Throgmorton says you're 'entirely reformed'. He lets you keep the vest.",
            "success": "An afternoon of polishing. The marrow gleams. So, oddly, do you.",
            "mild_success": "You polish one side to a high shine and run out of polish. Mr Throgmorton turns the dull side to the wall.",
            "mild_failure": "You rub off some of the gold. Underneath is more marrow. The committee would rather you hadn't found that out.",
            "failure": "Mr Throgmorton blows the whistle every time your hand goes near it. It takes until dark to do one end.",
            "critical_failure": "The marrow slips, rolls the length of the tent and knocks over the cake table. Your punishment now lasts into next summer.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"stress": -1},
            "sets": {"rep": {"neighbours": "+1"}},
        },
        {
            "label": "Run the tombola",
            "description": "Honest work, under close watch.",
            "critical_success": "Your tombola raises a record sum, and the town decides you're a lovable troublemaker. There's even a clap.",
            "success": "Tickets sell, nobody goes missing and neither does the cash box. The vicar shakes your hand.",
            "mild_success": "You run it well enough. People keep counting their change in front of you, so that you notice.",
            "mild_failure": "Nobody will buy a ticket from 'the marrow burglar'. You buy several yourself out of embarrassment.",
            "failure": "You win the star prize at your own tombola. There is uproar.",
            "critical_failure": "The cash box goes missing. It wasn't you. Nobody, not one person, believes it wasn't you.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-M"},
            "checks": {"social": 1},
            "sets": {"rep": {"neighbours": "+1"}},
            "money_lost": {"mild_failure": "-XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "mus_quiz_night",
                                "option": "run_the_tombola",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You've run a museum tombola. Tickets fly, the money adds up and the vicar shakes your hand.",
                }
            ],
        },
        {
            "label": "Befriend Mr Throgmorton",
            "description": "Ninety years old. Must have some stories.",
            "critical_success": "He confesses that he stole the Golden Marrow himself in 1961 and put it back. You are now the only two who know. He gives you his spare whistle.",
            "success": "He shares his flask and tells you about the Great Courgette Forgery. By teatime you're firm friends.",
            "mild_success": "He thaws a little and lets you sit on the arm of the deckchair.",
            "mild_failure": "He falls asleep while you're still trying to charm him. You guard the marrow yourself, and feel cross about it.",
            "failure": "He thinks you're planning to rob him. The whistle goes for a solid minute.",
            "critical_failure": "You lean on the deckchair and it folds up with him inside. The committee has a special meeting about you.",
            "effects": {"social": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Do it badly and on purpose",
            "description": "They can make you polish. They can't make you care.",
            "critical_success": "Your careless bunting is mistaken for modern art and wins a rosette. Crime, it turns out, sometimes pays.",
            "success": "You do the bare minimum with great skill and are sent home early just to get rid of you.",
            "mild_success": "You hide behind the leeks, doing nothing, for most of it. Only the leeks know.",
            "mild_failure": "Mr Throgmorton watches you not working for three solid hours, then makes you do it all again.",
            "failure": "You're reported for standing around lazily. Your hours double.",
            "critical_failure": "You kick a bucket in protest and it goes through the glass of the trophy cabinet. That's yours to pay for.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": -120},
        },
    ],
}
