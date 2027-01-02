# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   car_verdict [car/car_verdict.py]: any option on a loss (in 2 days), if its conditions hold
# --- End of story links ---

# The start of most car trouble.

EVENT = {
    "id": "car_noise",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {
        "flags": [
            "item_car",
            "-disaster_car",
        ],
    },
    "weight": 1.5,
    "title": "The Noise",
    "description": "Your car has started making a noise. It goes 'ka-thunk' on left turns and 'eeee' on right ones. Going straight on, it just sighs.",
    "options": [
        {
            "label": "Take it to the garage now",
            "description": "Catch it early.",
            "critical_success": "A conker. There was a conker in the engine. He takes it out, free of charge, and keeps it.",
            "success": "A loose metal part. Ten minutes, job done, silence.",
            "mild_success": "He finds a loose part and tightens it, slowly, while charging by the hour.",
            "mild_failure": "He can't make it do the noise. The moment you drive off, it does the noise.",
            "failure": "The mechanic fixes a different noise entirely. The first one is still there.",
            "critical_failure": "The mechanic opens the bonnet, turns pale and closes it again. It's far worse than it sounds.",
            "effects": {
                "money": "-M",
            },
            "failure_sets": {
                "flags": [
                    "disaster_car",
                ],
            },
            "failure_followup": {
                "event": "car_verdict",
                "in_days": 2,
            },
        },
        {
            "label": "Turn the radio up",
            "description": "If you can't hear it, it isn't happening.",
            "critical_success": "The noise was the radio all along. Your taste in music takes the blame.",
            "success": "You never hear it again. Problem solved, as far as you're concerned.",
            "mild_success": "The noise gives up after a week of brass band music. Mostly.",
            "mild_failure": "It works until the first quiet song. Ka-thunk.",
            "failure": "The noise learns the songs and joins in, off the beat.",
            "critical_failure": "The noise gets louder than the radio. Then louder than the lorries.",
            "effects": {
                "happiness": "+S",
            },
            "checks": {
                "happiness": 1,
            },
            "failure_sets": {
                "flags": [
                    "disaster_car",
                ],
            },
            "failure_followup": {
                "event": "car_verdict",
                "in_days": 2,
            },
        },
        {
            "label": "Poke about under the bonnet yourself",
            "description": "You've seen it done.",
            "critical_success": "You fix it, and two faults you didn't know about. The neighbours start bringing you their cars.",
            "success": "A loose hose. You clip it back and feel like a genius.",
            "mild_success": "You find the problem, a loose pipe flapping, and tie it back with a shoelace.",
            "mild_failure": "You tighten the wrong thing very, very tightly.",
            "failure": "You put everything back and have three parts left over.",
            "critical_failure": "Something springs out. You don't know what it was, and neither does the car.",
            "effects": {
                "intelligence": "+S",
            },
            "checks": {
                "intelligence": 1,
            },
            "failure_sets": {
                "flags": [
                    "disaster_car",
                ],
            },
            "failure_followup": {
                "event": "car_verdict",
                "in_days": 2,
            },
        },
    ],
}
