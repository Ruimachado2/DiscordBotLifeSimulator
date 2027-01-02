# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_home_junk_drawer_depths [home_life/after_home_junk_drawer_depths.py]: shut_it_firmly_and_walk_away on a loss (in 2 to 8 days)
#   after_home_junk_drawer_depths_well [home_life/after_home_junk_drawer_depths_well.py]: shut_it_firmly_and_walk_away on a win (in 2 to 8 days)
# --- End of story links ---

# The Junk Drawer

EVENT = {
    "id": "home_junk_drawer_depths",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Junk Drawer",
    "description": (
        "You open the kitchen drawer to find one (1) pair of scissors. "
        "Instead you find a key to nothing, forty-one batteries of unknown "
        "charge, a takeaway menu for a restaurant that closed in 2009 and a "
        "tape measure that has clearly been in there longer than you have.\n\n"
        "The drawer does not want to close. It also does not want to be tidied."
    ),
    "options": [
        {
            "label": "Empty it all and sort it",
            "description": "Piles. Labels. Order.",
            "critical_success": "Under the batteries you find an old envelope with real money in it. The drawer now holds only scissors and tape, and you feel like a new person.",
            "success": "Three bags of rubbish, one small pile of useful things and a drawer that shuts with a sigh. The scissors are right at the front.",
            "mild_success": "Most of it is sorted. The key to nothing goes back in, because you can't bring yourself to bin it.",
            "mild_failure": "Halfway through, you find a photo and spend an hour looking at it. The kitchen floor is now the junk drawer.",
            "failure": "You sort it, then realise the 'useful' pile is just the junk drawer again but in a bowl.",
            "critical_failure": "The tape measure springs out and snaps back across your knuckles. You sit on the floor with a drawer's worth of rubbish and a throbbing hand.",
            "checks": {"intelligence": 1, "fitness": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Test every battery",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "invent_cat_translator",
                                "option": "switch_it_off_and_pretend_it_never_happened",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "One of them brings the cat collar back to life. 'About time,' says a voice from the drawer. You feel clever.",
                },
                {
                    "conditions": {"happened": [{"event": "home_missing_remote"}]},
                    "success": "A dozen still work. Enough to keep the telly remote going the next time it gets lost.",
                },
            ],
            "description": "One of them has to work.",
            "critical_success": "Thirty-eight of them work! You fill the remote, the torch and the smoke alarm, and sell the rest as a 'bulk lot' for a tidy sum.",
            "success": "A dozen still hold a charge. Every gadget in the house is suddenly very lively, and you feel clever.",
            "mild_success": "Four work. The rest go in the bin, which feels like a victory of sorts.",
            "mild_failure": "Testing them on your tongue is not a good idea. You get a small shock and no useful batteries.",
            "failure": "None of the forty-one work. You buy a new pack, which promptly goes in the drawer.",
            "critical_failure": "You mix up the live and flat ones. The torch you just fixed flickers, pops and takes the hall light with it.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "stress": "+XS"},
        },
        {
            "label": "Buy a new pair of scissors",
            "description": "Avoid the drawer entirely.",
            "critical_success": "You buy a cheap pair, and a stylish desk tidy comes free. The drawer stays shut and you never think about it again.",
            "success": "A shiny new pair of scissors costs less than a coffee. The drawer is not mentioned again.",
            "mild_success": "You buy scissors, and then an impulse tin of biscuits. Worth it.",
            "mild_failure": "The new scissors can't cut paper. You are back where you started, a bit poorer.",
            "failure": "You buy scissors, then find the old pair in the drawer anyway. You now own two, and neither is sharp.",
            "critical_failure": "You buy a pack of ten scissors by mistake. They all go in the drawer. It closes slightly less than before.",
            "checks": {"money": 1},
            "effects": {"money": "-S", "stress": "-S"},
        },
        {
            "label": "Shut it firmly and walk away",
            "description": "Some drawers should be left alone.",
            "critical_success": "The drawer shuts with a gentle click, perfectly. You pass it every day with a quiet nod of respect.",
            "success": "It takes a hip bump, but it shuts. You use a spoon instead of scissors, and nobody notices.",
            "mild_success": "It shuts after a hard shove. Something inside rattles in protest.",
            "mild_failure": "The drawer stays slightly open, like a sulking mouth, for the rest of the week.",
            "failure": "You catch your finger in it, then spend the evening reading the takeaway menu from 2009 out of spite.",
            "critical_failure": "The drawer jams, then bursts open as you walk past. The tape measure goes for your shins. You are not sure who won.",
            "critical_failure_effects": {"health": -20},
            "checks": {"health": 1},
            "effects": {"stress": "-S", "happiness": "+XS"},
        },
    ],
}
