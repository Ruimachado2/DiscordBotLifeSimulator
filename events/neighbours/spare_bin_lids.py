# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_neighbour_spare_bin_lids [neighbours/after_neighbour_spare_bin_lids.py]: run_a_street_lid_amnesty on a win (in 2 to 8 days)
#   after_neighbour_spare_bin_lids_badly [neighbours/after_neighbour_spare_bin_lids_badly.py]: run_a_street_lid_amnesty on a loss (in 2 to 8 days)
# --- End of story links ---

# The Spare Bin Lids

EVENT = {
    "id": "neighbour_spare_bin_lids",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Spare Bin Lids",
    "description": (
        "After a windy night, the street's wheelie bin lids are all over "
        "the place. You have somebody else's on your bin, your own is in "
        "a hedge two doors down, and a third has landed on the roof of "
        "a car.\n\n"
        "A small group of neighbours is gathering in dressing gowns."
    ),
    "options": [
        {
            "label": "Run a street lid amnesty",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "war_battle", "option": "charge_in_with_a_bin_lid"}]
                    },
                    "mild_success": "Whoever charged a saucer with a bin lid is now running a lid amnesty. People comply, warily.",
                    "success": "Nobody argues with someone who once held a bin lid at the Battle of Cherry Close. Every lid goes home.",
                    "critical_success": "Somebody starts clapping. The street presents you with your own battle lid, polished.",
                    "failure": "Somebody says you only want the lids back for another war, and it turns into a debate about that.",
                },
            ],
            "description": "Everyone brings a lid. Everyone leaves with one.",
            "critical_success": "In ten minutes every lid is back where it belongs. A neighbour pours coffee, and for once the street feels like a street.",
            "success": "Lids are swapped, thanks are exchanged and it all goes strangely well.",
            "mild_success": "Most lids find their owners. A man at number 12 takes home the lid nobody wants.",
            "mild_failure": "Two neighbours insist the same lid is theirs. It takes a long time to settle.",
            "failure": "The amnesty turns into a debate about whose lid was whose in 1998.",
            "critical_failure": "A lid is accidentally thrown, a car alarm goes off and everyone runs away.",
            "checks": {"social": 1},
            "effects": {"social": "+L", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Quietly take your lid and leave",
            "description": "Not your business. Mostly.",
            "critical_success": "You find your lid in the hedge, take it home and are back in bed before anyone notices.",
            "success": "You slip out, grab the right lid and slip back in. Efficient.",
            "mild_success": "You get a lid. It is not your lid, but it fits well enough.",
            "mild_failure": "You pick up the wrong lid and are spotted by a neighbour who knows the number on it.",
            "failure": "You get a lid, and a lecture from a lady who watched you from her window.",
            "critical_failure": "You trip over a lid in the dark, and the noise of your fall wakes the whole street.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Take a lid to the roof of the car",
            "description": "Heroic. Probably unwise.",
            "critical_success": "You climb up, rescue the lid and are applauded by the whole street. It is the high point of your year.",
            "success": "You get the lid down, and the car's owner thanks you.",
            "mild_success": "You get the lid, plus a faint scratch on the roof. You leave a few coins under the wiper.",
            "mild_failure": "You balance on the car bumper and fail, in front of everyone.",
            "failure": "The lid is stuck. You pull, it pops loose, and a lot of leaves land on your face.",
            "critical_failure": "You slip off the bumper, the car alarm goes off and the owner opens an upstairs window.",
            "checks": {"fitness": 1},
            "money_lost": {"mild_success": "-XS"},
            "effects": {"social": "+M", "fitness": "+XS"},
            "failure_effects": {"health": "-S", "social": "-S"},
        },
        {
            "label": "Buy a stretchy strap for next time",
            "key": "buy_a_bungee_for_next_time",
            "description": "Better than another amnesty.",
            "critical_success": "The strap holds your lid through every storm. Neighbours ask where you got it, and you become the street's bin expert.",
            "success": "A neat little strap and a secure lid. You feel smug and organised.",
            "mild_success": "The strap does its job, mostly. Windy nights are still a worry.",
            "mild_failure": "The strap is too short. You tie it to the fence instead, which is not the plan.",
            "failure": "The strap goes round the bin, and the lid, and, somehow, your own wrist.",
            "critical_failure": "The strap snaps back in the wind and gives you a nasty smack on the cheek.",
            "checks": {"money": 1},
            "effects": {"money": "-XS", "stress": "-S", "happiness": "+S"},
            "failure_effects": {"health": "-XS"},
        },
        {
            "label": "Call a lid parade",
            "description": "Every lid, on the pavement, now.",
            "critical_success": "Every lid's home in five minutes, and somebody's polished yours.",
            "success": "A lid for every bin, and yours is handed to you first.",
            "mild_success": "Lids are matched to bins. Nearly all of them.",
            "mild_failure": "It takes all morning, and yours comes back cracked.",
            "failure": "They parade in dressing gowns, and in a gust all the lids leave together.",
            "critical_failure": "There's one lid too few, and it's decided that the Chief will go without.",
            "key": "member_lid_parade",
            "conditions": {
                "flags": [
                    "member_neighbours",
                ],
            },
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "difficulty": "easy",
        },
    ],
}
