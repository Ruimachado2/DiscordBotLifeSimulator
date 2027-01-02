# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_rebel_last_bus_terminus [adolescence/after_rebel_last_bus_terminus.py]: wait_with_the_sheep on a win (in 2 to 8 days)
# --- End of story links ---

# The Last Bus to the Terminus

EVENT = {
    "id": "rebel_last_bus_terminus",
    "stages": ["teen"],
    "title": "The Last Bus to the Terminus",
    "description": (
        "You fell asleep on the 42 and woke up at the end of the line, in a "
        "car park with a bus shelter and a single sheep. The driver has gone "
        "for a sandwich. Your phone has three per cent battery.\n\n"
        "The next bus back is, according to the timetable, 'sometime'."
    ),
    "options": [
        {
            "label": "Walk home",
            "description": "It can't be that far.",
            "critical_success": "You find a shortcut over a field and arrive home in half the time, feeling like an explorer.",
            "success": "A long, quiet walk, and you get home with a lot of fresh air and a new view of the town.",
            "mild_success": "It's further than it looked, but you make it before dark.",
            "mild_failure": "You take a wrong turn and end up at the sewage works. You smell it for days.",
            "failure": "It rains. You are soaked by the time you find a road with a sign.",
            "critical_failure": "You walk in a perfect circle and arrive back at the sheep, who looks unsurprised.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"fitness": "+S", "stress": "+S"},
        },
        {
            "label": "Wait with the sheep",
            "description": "The bus will come back.",
            "critical_success": "The sheep is a good listener. The bus returns, and the driver gives you a free ticket.",
            "success": "The bus returns after an hour. You and the sheep part on good terms.",
            "mild_success": "The bus returns after two hours, and you've got through your whole playlist.",
            "mild_failure": "The bus does come, but it's a different 42, going somewhere else.",
            "failure": "The sheep gets bored and leaves. You are left with the timetable.",
            "critical_failure": "The driver returns, parks the bus and goes home. Nobody told you.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Ring home",
            "description": "Face the music.",
            "critical_success": "Your mum is calm, kind and in a car within ten minutes. She even stops for chips.",
            "success": "Your mum collects you with a sigh and only a short speech.",
            "mild_success": "Your mum comes, with a long speech and the heater on.",
            "mild_failure": "The phone dies halfway through the call. You hear her say 'where?' and then silence.",
            "failure": "Your mum comes, brings a flask of tea, and tells everyone about it for a year.",
            "critical_failure": "The phone dies at 'hello'. Your mum calls the police, who find you before she gets in her car.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "-XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "rebel_phase", "option": "sneak_out", "outcome": "loss"}
                        ]
                    },
                    "success": "Your mum answers straight away. 'At least you rang this time,' she says, and comes to get you.",
                    "mild_success": "She collects you, after asking twice whether there was a concert involved.",
                    "failure": "'Did you climb out of a window to get there?' You didn't, this time. It's a long drive home.",
                }
            ],
        },
        {
            "label": "Ask the driver for a lift",
            "description": "He must have a plan.",
            "critical_success": "The driver, still chewing, says 'hop on' and drives you to your door, narrating the route like a tour guide.",
            "success": "He agrees, and you ride home in the front seat, which feels like a promotion.",
            "mild_success": "He drops you a mile from home, and says it's company policy.",
            "mild_failure": "He makes you wait until he finishes the sandwich, which is a very long sandwich.",
            "failure": "He says he isn't allowed and eats his sandwich more slowly to prove it.",
            "critical_failure": "He says he isn't allowed to drive anyone without a ticket and sells you one. For a different bus.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
            "money_lost": {"critical_failure": "-XS"},
        },
        {
            "label": "Ring {friend}",
            "description": "They'd help you. Probably.",
            "critical_success": "{friend} arrives on a borrowed bike for two with chips. It's the best night of the year, and you were only asleep for most of it.",
            "success": "{friend} talks to you the whole way home while you walk. It's hardly any distance like that.",
            "mild_success": "{friend} can't come, but stays on the line until your battery goes.",
            "mild_failure": "{friend} gets the wrong terminus. You both wait, at opposite ends of town.",
            "failure": "{friend} gets on the 42 to fetch you and falls asleep.",
            "critical_failure": "{friend} tells your mum, the school and most of the bus. People call you Terminus for a year.",
            "conditions": {"flags": ["best_friend"]},
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
