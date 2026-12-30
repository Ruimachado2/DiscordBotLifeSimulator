# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_date_cinema_recliner_stuck [dating_disasters/after_date_cinema_recliner_stuck.py]: ask_the_woman_behind_to_swap on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Recliner

EVENT = {
    "id": "date_cinema_recliner_stuck",
    "stages": ["young_adult", "adult"],
    "conditions": {"partner": "single"},
    "title": "The Recliner",
    "description": (
        "The cinema has fancy reclining seats, and you have both pressed the "
        "button. Your date's seat is now lying completely flat. Yours has "
        "gone upright and made a noise like a drawbridge.\n\n"
        "The film has started. A woman behind you has said 'shh' in a very "
        "pointed way. Your date, horizontal, gives you a thumbs up."
    ),
    "options": [
        {
            "label": "Press every button until it works",
            "description": "Brute force. Technology respects it.",
            "critical_success": "You find the one hidden button and your seat glides into perfect position. The whole row gives you a small round of applause, and your date squeezes your hand.",
            "success": "After a minute of buttons you find the one that works. Your date says you are good in a crisis, and it is the first thing they've said in a whisper.",
            "mild_success": "The seat settles at a slight angle. You watch the film leaning to the left, and your date finds it sweet.",
            "mild_failure": "The seat goes up, down, up and then reclines with a groan that drowns out the explosion. Your date puts a hand over their face.",
            "failure": "You press the button for 'call attendant' by mistake. A teenager arrives with a torch and the entire cinema watches.",
            "critical_failure": "Your seat tilts you forward so far you slide into the aisle, popcorn and all. The film is paused for you.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
        },
        {
            "label": "Lie flat next to your date",
            "description": "If you can't beat them, recline.",
            "critical_success": "You get your seat to go flat and watch the film side by side in the dark, like two people in a very odd shipwreck. By the credits you're holding hands, and it is perfect.",
            "success": "You both lie flat, staring at the ceiling and sharing popcorn. Your date says it's the best film they've heard all year.",
            "mild_success": "You can't see the screen, but you can hear it, and it's the nicest way to hear a film. Your date finds you very restful.",
            "mild_failure": "Lying flat, you fall asleep in the first ten minutes. Your date has to wake you with a nudge for the ending.",
            "failure": "You fall asleep and snore through the best scene. The woman behind you says 'shh' with real feeling.",
            "critical_failure": "You fall asleep and snore so loudly that the usher asks if you need a doctor. Your date, delighted, films it.",
            "checks": {"happiness": 1, "social": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"social": "-S", "happiness": "-S"},
        },
        {
            "label": "Ask the woman behind to swap",
            "description": "She has opinions. Maybe she has a working seat.",
            "critical_success": "She turns out to be a retired cinema manager and fixes both seats with a coin. She also gives you a free ticket voucher and a wink at your date.",
            "success": "She takes your seat with a sniff and gives you hers. Your date says you're brave and a bit mad.",
            "mild_success": "She doesn't swap but does hand you a leaflet on 'seat etiquette'. Your date reads it aloud in a whisper.",
            "mild_failure": "She says no, with a look that suggests you are lucky to be asking. Your date is quietly in awe.",
            "failure": "She says 'shh' and then hits you with her handbag. Your date has to explain you aren't a threat.",
            "critical_failure": "She stands up and tells the whole row about you. By the end of the film half the cinema knows your name.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"social": "-M", "stress": "+S"},
            "money_gained": {"critical_success": "+S"},
            "text_variants": [
                {
                    "conditions": {"cast": {"neighbour": "met"}},
                    "success": "{neighbour}, sitting next to her, swaps with you with a sniff and clearly plans to tell the whole street. Your date says you're brave.",
                    "mild_success": "{neighbour} swaps seats, but only after hearing how long you've been seeing each other.",
                    "failure": "'Shh,' says {neighbour}, sitting next to her, and then 'does your mother know you're out?'",
                }
            ],
        },
        {
            "label": "Fetch a member of staff",
            "description": "It's what they're there for.",
            "critical_success": "The attendant is a recliner genius, fixes both seats and gives you a free tub of popcorn. Your date says you're very sensible, which they mean as a compliment.",
            "success": "A kind attendant fixes the seats in seconds and apologises for the 'drawbridge'. You return to the film in time for the best bit.",
            "mild_success": "The attendant takes ten minutes but sorts it. You miss the opening, and your date fills you in with a running commentary.",
            "mild_failure": "The attendant is on a break, and the replacement is a teenager who has never seen a recliner before. You wait together.",
            "failure": "The attendant says the seats are 'working as intended' and goes back to their phone. Your date is baffled and very still.",
            "critical_failure": "You miss most of the film and get there just as the credits roll. Your date has gone to the car park to wait.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
        },
    ],
}
