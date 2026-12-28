# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   march_the_sea [appliance_march/march_the_sea.py]: tell_them_that_they_needn_t_come_back on a win (in 4 to 9 days)
# --- End of story links ---

# Appliances, epilogue after some of them stay at the seaside.

EVENT = {
    "id": "march_postcard",
    "title": "Wish You Were Here",
    "description": "There's a postcard on the mat. It's damp, and it's been written with a hot element.\n\n'DEAR YOU. WE HAV A HUT. TWIN TUB DOES THE TOWLS. KETTLE DOES TEAS. IT IS STIL THERE EVRY MORNING. THE C. WE CHEK.'\n\nThere's a ring at the bottom where somebody small and hot has signed it.",
    "followup_only": True,
    "after": {
        "event": "march_the_sea",
        "option": "tell_them_that_they_needn_t_come_back",
        "outcome": "win",
        "in_days": [
            4,
            9,
        ],
    },
    "options": [
        {
            "label": "Go and see them",
            "description": "It's only an hour on the bus.",
            "critical_success": "Over the hut there's a sign, and it's your name. It's spelt wrong. You wouldn't change it for anything.",
            "success": "They sit you in the best deckchair and won't hear of you paying. You talk until the lamp comes on.",
            "mild_success": "The kettle does you a tea, on the house. It's a bit salty.",
            "mild_failure": "You're served before they see that it's you. They give you your change, and then they're all embarrassed.",
            "failure": "You go on the one day that they're shut. There's a sign. 'GON TO C THE HILLS.'",
            "critical_failure": "They've been in the paper. The queue for the hut goes round the headland. The kettle waves, once, and gets back to it. You're moved along.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+L",
                "social": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_lost": {
                "mild_failure": "-XS",
            },
        },
        {
            "label": "Send them something",
            "description": "Descaler. Bunting. The sock.",
            "conduct": "kind",
            "critical_success": "The sock's been hung over the door of the hut. The washing machine writes, itself, to say that it's sorry, and that it had only wanted something to remember you by.",
            "success": "They put the bunting up the same day. You can see it from the train.",
            "mild_success": "You get a card back with one word on it. It's 'TA', with a ring round it.",
            "mild_failure": "You forget to put in the sock. It was the sock they wanted.",
            "failure": "The parcel comes back 'insufficient address'. You'd put 'The C'.",
            "critical_failure": "The descaler leaks on the postcard you'd put in, and on the postie, and a bit on the post office. It arrives very clean, and empty.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "standing": {
                "critical_success": {
                    "appliances": "+1",
                },
            },
        },
        {
            "label": "Ask for a share of the takings",
            "description": "They were your appliances.",
            "conduct": "selfish",
            "critical_success": "They send you half. They say that they'd put it by from the first day, and they'd only been waiting for you to ask.",
            "success": "They send you a fair share, with a receipt. The twin-tub's always been good with money.",
            "mild_success": "They send a bit. It's all in coppers, and it's hot.",
            "mild_failure": "They send you a voucher for one tea.",
            "failure": "You get a postcard of the sea, with 'NO' on it. It's quite a big 'NO'.",
            "critical_failure": "You get an envelope full of warm sand. They've worked out what they're owed, going right back to the first cup of tea, and they've enclosed the bill.",
            "checks": {
                "social": 1,
            },
            "difficulty": "hard",
            "effects": {
                "money": "+L",
            },
            "failure_effects": {
                "stress": "+S",
                "happiness": "-S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "standing": {
                "critical_failure": {
                    "appliances": "-2",
                },
                "failure": {
                    "appliances": "-1",
                },
            },
        },
        {
            "label": "Put it on the fridge",
            "description": "It'll want to see.",
            "critical_success": "You put it up at just the right height. After that there's one every month. The fridge is running out of door, and has never been prouder.",
            "success": "The fridge hums all evening. In the morning somebody's straightened it.",
            "mild_success": "You put it up with the letter C. The fridge hums.",
            "mild_failure": "You put it up too high. The fridge can only see the stamp.",
            "failure": "The magnet's gone to the seaside as well. It keeps falling off.",
            "critical_failure": "You put it on the fridge, and its light goes out. You hadn't thought. You sit with it for the rest of the evening.",
            "checks": {
                "happiness": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
    ],
}
