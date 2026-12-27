# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fitness_step_count_wager [fitness/step_count_wager.py]: take_the_wager, tie_the_pedometer_to_the_dog on a win (in 7 to 16 days)
# --- End of story links ---

EVENT = {
    "id": "fitness_gavin_rematch",
    "faction": "neighbours",
    "title": "Gavin Has Been Training",
    "description": "Gavin from next door has not got over the wager. He is on your path at seven in the morning in a headband, with two pedometers, one on each wrist. 'Double or nothing,' he says. 'I've been walking.'",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "followup_only": True,
    "after": [
        {
            "event": "fitness_step_count_wager",
            "option": "take_the_wager",
            "in_days": [7, 16],
            "outcome": "win",
        },
        {
            "event": "fitness_step_count_wager",
            "option": "tie_the_pedometer_to_the_dog",
            "in_days": [7, 16],
            "outcome": "win",
        },
    ],
    "options": [
        {
            "label": "Accept, double or nothing",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "money": "+S", "happiness": "+M"},
            "failure_effects": {"health": "-S", "happiness": "-S"},
            "critical_failure": "You both refuse to stop and are found at dawn still circling the block.",
            "failure": "Gavin beats you by three hundred steps and does a lap of honour. Slowly, because of his feet.",
            "mild_failure": "You forget to wear the pedometer on your best day.",
            "mild_success": "A dead heat, near enough. You agree never to speak of the money.",
            "success": "You win, clearly this time. Gavin pays up in silence and takes off the headband.",
            "critical_success": "You win by miles and he asks, quite humbly, if you'd walk with him on Sundays.",
        },
        {
            "label": "Check Gavin's second pedometer",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"social": "-M"},
            "critical_failure": "You accuse him in front of the whole street and the second pedometer turns out to be a watch.",
            "failure": "He is deeply hurt and shows you his blisters as evidence.",
            "mild_failure": "You can't work the buttons and reset both of his. He is not pleased.",
            "mild_success": "It counts when he waves his arm. He admits to 'some waving'.",
            "success": "It's strapped to his electric whisk. He laughs until he has to sit on your wall.",
            "critical_success": "Whisk, washing machine, the lot. He confesses, pays up and asks you not to tell his wife.",
        },
        {
            "label": "Suggest you just go for a walk",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-M", "fitness": "+S"},
            "failure_effects": {"stress": "+XS"},
            "critical_failure": "He power-walks the whole way, shouting numbers.",
            "failure": "Halfway round you disagree about the route and go home separately.",
            "mild_failure": "It rains, and he blames you for suggesting it.",
            "mild_success": "A bit competitive, but pleasant enough.",
            "success": "You walk and talk for an hour. He only checks his wrists twice.",
            "critical_success": "He admits he started all this because he wanted someone to walk with. You're booked for Tuesdays.",
        },
        {
            "label": "Hide behind the curtains",
            "effects": {"stress": "-S"},
            "failure_effects": {"social": "-S"},
            "critical_failure": "He waits on your path all day, counting aloud.",
            "failure": "He saw the curtain move. So did the rest of the street.",
            "mild_failure": "He posts a certificate reading 'Chicken' through the door.",
            "mild_success": "He gives up after twenty minutes and marches off.",
            "success": "He decides he has won by default and is happy at last.",
            "critical_success": "You watch him parade past with a homemade medal, the happiest man on the road.",
        },
    ],
}
