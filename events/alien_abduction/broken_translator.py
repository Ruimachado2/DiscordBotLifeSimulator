# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   alien_sea_area [alien_abduction/sea_area.py]: reply_in_the_shipping_forecast on high failure (in 2 to 8 days)
# --- End of story links ---

# The Translator Is Stuck on Weather

EVENT = {
    "id": "alien_broken_translator",
    "stages": ["young_adult", "adult", "senior"],
    "weight": 0.3,
    "title": "The Translator Is Stuck on Weather",
    "description": (
        "You are beamed up for a short chat. The alien's translating machine is stuck, and everything it says comes out like a radio weather report for ships.\n\n'Dogger, Fisher, German Bight,' it says, in a very serious voice. 'Wind from the southwest, changing. Rain later. We should like to ask about your species. Good, sometimes poor.'"
    ),
    "options": [
        {
            "label": "Reply like a sea weather report",
            "key": "reply_in_the_shipping_forecast",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "alien_sea_area",
                                "option": "take_the_job_seriously",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "It recognises the voice of Sea Area Zog. You chat about waves as fellow experts and part with a bow.",
                    "failure": "Your forecasts for Zog have been discussed aboard. You're given a second sea area to make up for them.",
                },
            ],
            "description": "Talk the way they talk.",
            "critical_success": "You deliver a flawless reply. The alien weeps, bows and makes you an honorary pilot of sea areas.",
            "success": "You hold a perfectly good conversation about Viking and Forties. Everyone parts with a bow.",
            "mild_success": "It mostly works. You agree on 'Lundy, moderate' and wave goodbye.",
            "mild_failure": "You say 'Fastnet, gale warning' by mistake and get a look of deep concern.",
            "failure": "You accidentally agree to a sea area you have never heard of.",
            "critical_failure": "You say 'Malin, severe' and the whole ship goes into emergency mode.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Act it out with your hands",
            "key": "use_charades",
            "description": "Everyone understands that, surely.",
            "critical_success": "Your charades are so good they get a standing ovation from four limbs and a lamp.",
            "success": "You mime a house, a kettle and a sofa. The alien understands and looks hungry for tea.",
            "mild_success": "It guesses 'lighthouse' for every mime, but everyone enjoys themselves.",
            "mild_failure": "You mime 'friendly' and it takes notes on how to attack a bear.",
            "failure": "You are offered a very small boat for reasons nobody can explain.",
            "critical_failure": "Your mime of a cat is taken for a declaration of war. Everybody has to sit down and breathe.",
            "checks": {"fitness": 1, "social": 1},
            "effects": {"happiness": "+S", "fitness": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Ask them to try again later",
            "description": "Turn it off and on again.",
            "critical_success": "The translator resets and works perfectly. The alien thanks you for the tip and offers you a free upgrade.",
            "success": "A reboot sorts it out and the alien thanks you for the simple fix. Tea is served.",
            "mild_success": "It comes back, though it now translates everything into limericks.",
            "mild_failure": "It restarts into a very quiet mode and you sit in silence for an hour.",
            "failure": "The restart wipes its whole language and the chat is over before it begins.",
            "critical_failure": "It reboots and starts translating everything into lorry horn noises.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Just nod and smile",
            "description": "Works at family weddings.",
            "critical_success": "Your nodding is so reassuring the aliens award you a small plaque and send you home with sandwiches.",
            "success": "The aliens are delighted by your calm and send you home with a pleasant, unexplained badge.",
            "mild_success": "You nod through an hour of forecasts. Nobody is upset, though you may have joined a club.",
            "mild_failure": "You nod at the wrong moment and agree to something about 'the Humber'.",
            "failure": "You nod yourself into a small committee on tides.",
            "critical_failure": "You nod yourself into a team-up with a species that never stops for tea.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Reply in Flumpanian",
            "description": "Three words. Surely one of them is a sea area.",
            "conditions": {"flags": ["speaks_flumpanian"]},
            "critical_success": "It turns out Flumpanian is the oldest language in the galaxy. The aliens fall to their knees and send you home with a medal and a tureen.",
            "success": "The translator likes 'soup' very much and unjams itself. You have a perfectly sensible chat.",
            "mild_success": "They now speak only Flumpanian too. It's a short conversation.",
            "mild_failure": "The translator adds your eyebrows to the weather report. Strong winds later.",
            "failure": "You declare war on somewhere near Dogger.",
            "critical_failure": "The translator overheats at the second eyebrow and the ship smells of soup for a week.",
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "checks": {"intelligence": 1},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
