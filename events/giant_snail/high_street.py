# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   giant_snail_front_garden [giant_snail/front_garden.py]: lure_it_out_with_lettuce on a loss (next day)
# --- End of story links ---

# A snail the size of a bull is parked across the high street.

GORDON = {
    "happened": [
        {"event": "disaster_start_one_snail", "option": "adopt_the_snail", "outcome": "win"}
    ]
}

EVENT = {
    "id": "giant_snail_high_street",
    "title": "Snail Across the High Street",
    "once": True,
    "description": "A snail the size of a bull has come to town. It's parked across the high street, being perfectly polite, and the queue behind it reaches the chip shop.\n\nIt has a stripy shell. It's looking at you.",
    "options": [
        {
            "label": "Lure it out with lettuce",
            "description": "All the lettuce in town. Somebody has to.",
            "critical_success": "You lay a trail of little lettuces all the way to the water meadows. It follows like a lamb, and the town carries you back on their shoulders.",
            "success": "It follows your lettuce out past the last house. The high street cheers you.",
            "mild_success": "It gets as far as the edge of town. Slowly. You miss your tea, but the road's clear.",
            "mild_failure": "It eats the lettuce and follows you home instead.",
            "failure": "It isn't interested in lettuce. It's interested in you. It follows you home.",
            "critical_failure": "It follows you home, through the garden gate, with the gate.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"success": {"neighbours": "+1"}, "critical_success": {"neighbours": "+2"}},
        },
        {
            "label": "Report it to the council",
            "description": "There'll be a form.",
            "critical_success": "The council gives it a parking permit, a small salary and you a plaque for spotting it.",
            "success": "The council gives it a parking permit and says it was all your idea.",
            "mild_success": "They send a man with a cone. The cone helps a little. He thanks you for it.",
            "mild_failure": "You're asked to supervise it until Monday. It's a long weekend.",
            "failure": "You're made its official supervisor, and it parks on double yellow lines. The ticket is yours.",
            "critical_failure": "The council rules that the snail is yours. So are its parking fines, back to Tuesday.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"failure": "-S", "critical_failure": "-M"},
            "standing": {"success": {"council": "+1"}, "critical_success": {"council": "+1"}},
        },
        {
            "label": "Climb on",
            "description": "Well, when else?",
            "critical_success": "You lead a slow, glorious parade with a brass band behind. People will talk about it for years.",
            "success": "You ride it the length of the high street, waving. It's the grandest quarter of an hour of your life.",
            "mild_success": "You get a short ride and a very sticky pair of trousers.",
            "mild_failure": "You get on. Getting off is another matter. You're there until tea.",
            "failure": "You're still up there at bedtime. Someone passes you a blanket on a rake.",
            "deadly": "Rode a giant snail up the side of the bank and came off at the top",
            "critical_failure": "It goes up the side of the bank with you on it, turns upside down at the edge of the roof and stops to think. It can think for longer than you can hold on.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
        },
        {
            "label": "Talk to it quietly",
            "key": "have_a_quiet_word",
            "description": "Person to snail.",
            "text_variants": [
                {
                    "conditions": GORDON,
                    "critical_success": "Its eyes come down to yours and stay there. It seems to know you. It puts a lost wallet at your feet, then slides happily off.",
                    "success": "It tilts its stripy shell, exactly as somebody used to on your windowsill. Then it moves aside, just for you.",
                    "mild_success": "It seems to recognise you, though it can't say from where. It moves over a bit.",
                }
            ],
            "critical_success": "It tells you where somebody dropped a wallet in 1998, then slides happily off.",
            "success": "You explain about the buses. It thinks it over and moves aside.",
            "mild_success": "It listens to all of it and moves over enough for a bicycle.",
            "mild_failure": "It hears you out, then goes to sleep.",
            "failure": "It takes offence and draws into its shell, still across the road.",
            "critical_failure": "It is very offended and sticks your shoes to the pavement with slime. You walk home in your socks.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S", "stress": 15},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-XS"},
        },
    ],
}
