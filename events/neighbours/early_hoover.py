# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   neighbour_something_bigger [neighbours/something_bigger.py]: bang_the_ceiling_with_a_broom on a loss (in 3 to 7 days), if its conditions hold
# --- End of story links ---

# The Early Hoover

EVENT = {
    "id": "neighbour_early_hoover",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"living": ["shared", "own_place"]},
    "title": "The Early Hoover",
    "description": (
        "At 6.45 on a Sunday, the neighbour upstairs begins to hoover. "
        "It is not a casual hoover. It is thorough, moving furniture "
        "and covering the whole ceiling above your bed twice.\n\n"
        "You lie there, wide awake, listening to your own light fitting swing."
    ),
    "options": [
        {
            "label": "Knock on their door politely",
            "description": "Gently. With a smile.",
            "critical_success": "They are mortified, apologise, and give you a plant. The hoover is never heard before nine again.",
            "success": "They apologise and promise to hoover later. You get your Sunday back.",
            "mild_success": "They agree to start at eight. It is the best you will get.",
            "mild_failure": "They say they have 'always done it at this time' and close the door gently.",
            "failure": "You knock and they do not hear you over the hoover. You knock again, and again.",
            "critical_failure": "They open the door in a dressing gown, hoover in hand, and give you a long speech on cleanliness.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Bang the ceiling with a broom",
            "description": "A universal language.",
            "critical_success": "The hoover stops dead. After a long silence you hear footsteps going to bed. You win.",
            "success": "The hoover pauses, and then moves to another room. Victory, of a kind.",
            "mild_success": "They turn it down a notch. You can still hear it, with a feeling of satisfaction.",
            "mild_failure": "They hoover louder in reply. The war has begun.",
            "failure": "The broom snaps through the plaster and a small shower of ceiling falls on the bed.",
            "critical_failure": "They bang back and then, ominously, begin to move the piano.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M", "money": "-S"},
        },
        {
            "label": "Get up and do something useful",
            "description": "If you are up, you are up.",
            "critical_success": "You get up, bake, tidy, and end the day with a spotless flat and a very smug feeling.",
            "success": "You use the early start well. By ten you have done a week of chores.",
            "mild_success": "You get up and do a bit of this and that, and feel pleasantly tired.",
            "mild_failure": "You stand in the kitchen not knowing what to do and eat cereal at 7am.",
            "failure": "You start four jobs and finish none. By noon you are in a bad mood and no cleaner.",
            "critical_failure": "You stub your toe, drop the kettle and have a bad temper before breakfast.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "intelligence": "+XS"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Put in earplugs and defy them",
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "goose_lodger",
                        ],
                    },
                    "mild_success": "The hoover you can bear. The goose honking back at it, less so.",
                    "failure": "Your lodger takes the hoover as a challenge and honks back through the ceiling until lunch.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "home_smoke_alarm_chirp",
                            },
                        ],
                    },
                    "success": "After the night of the chirp, a hoover is nothing. You sleep like a veteran.",
                },
            ],
            "description": "You will not be moved.",
            "critical_success": "The earplugs are magic. You sleep until eleven and wake up feeling reborn.",
            "success": "You drift off, and the hoover becomes distant waves. Lovely.",
            "mild_success": "You sleep in short bursts. It is not Sunday as you planned, but it is rest.",
            "mild_failure": "One earplug falls out in the night, leaving you half deaf and half furious.",
            "failure": "The earplugs vibrate with the hoover. You can feel it in your teeth.",
            "critical_failure": "An earplug goes in too far and a short, quiet trip to the chemist follows.",
            "checks": {"health": 1},
            "effects": {"health": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
