# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   ascent_the_blank_invitation [humble_ascent/ascent_the_blank_invitation.py]: any option except hand_it_back_and_say_no_thank_you (in 1 to 2 days)
# Always books:
#   ascent_night_with_bartholomew [humble_ascent/ascent_night_with_bartholomew.py]: any option (in 1 to 2 days), if its conditions hold
# --- End of story links ---

# The Humble Ascent, part two: be unimpressive on purpose.

EVENT = {
    "id": "ascent_the_modest_trial",
    "title": "The Modest Trial",
    "description": "Three elders sit behind a trestle table with a beige cloth. You are to be unimpressive for one whole afternoon.\n\n'Deliberately,' says the eldest. 'But not so that anyone can tell you're trying. We've had people overdo it.'",
    "faction": "cult",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "after": [
        {
            "event": "ascent_the_blank_invitation",
            "option": "accept_very_quietly",
            "in_days": [1, 2],
        },
        {
            "event": "ascent_the_blank_invitation",
            "option": "read_the_card_very_carefully",
            "in_days": [1, 2],
        },
        {
            "event": "ascent_the_blank_invitation",
            "option": "mention_that_you_keep_the_bell",
            "in_days": [1, 2],
        },
    ],
    "conditions": {"form": "human", "flags": ["llama_follower"]},
    "options": [
        {
            "label": "Make a perfectly ordinary sandwich",
            "description": "No sauce. No cutting into triangles.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": 15},
            "sets": {"flags": ["ascent_unremarkable"]},
            "failure_sets": {"flags": ["ascent_showy"]},
            "critical_success": "It is so dull that one elder falls asleep looking at it. There is no higher mark.",
            "success": "Two slices, something in between. The elders can't think of a thing to say about it. You pass.",
            "mild_success": "It leans a bit, interestingly, but they let it go. You pass.",
            "mild_failure": "You cut the crusts off without thinking. 'Crusts,' says an elder, and writes it down.",
            "failure": "It's delicious. There's no hiding it. They ask for seconds and mark you down.",
            "critical_failure": "You add a sprig of parsley. An elder has to be taken outside.",
        },
        {
            "label": "Tell them about your week, dully",
            "description": "Start with Monday. Stay there.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-S"},
            "sets": {"flags": ["ascent_unremarkable"]},
            "failure_sets": {"flags": ["ascent_showy"]},
            "critical_success": "You get as far as Monday lunchtime in two hours. The elders weep, very slowly.",
            "success": "Nothing happens in your week at tremendous length. Magnificent. You pass.",
            "mild_success": "There's one slightly interesting bit about a bus, but you hurry past it. You pass.",
            "mild_failure": "An elder leans in at Wednesday, wanting to know what happens. That's a fault.",
            "failure": "Your week turns out to be rather exciting. You hadn't noticed. They had.",
            "critical_failure": "You stop at the most exciting part. All three demand the rest, and hate you for it.",
        },
        {
            "label": "Juggle, badly, on purpose",
            "description": "Drop things with real skill.",
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"health": "-XS", "social": "-S"},
            "sets": {"flags": ["ascent_unremarkable"]},
            "failure_sets": {"flags": ["ascent_showy"]},
            "critical_success": "You drop all three balls so plainly, and so without comedy, that they carve a note of it in the table.",
            "success": "You throw one ball and miss it. Then you do that again. A very humble act. You pass.",
            "mild_success": "You nearly catch one, but recover by dropping it. You pass.",
            "mild_failure": "Your dropping gets a laugh. Laughs are showing off.",
            "failure": "By pure accident you juggle five. Gasps all round.",
            "critical_failure": "You slip on your own ball and turn it into a triple somersault. There is applause, and horror.",
        },
        {
            "label": "Leave off your High Acolyte hood",
            "description": "Be nobody for an afternoon.",
            "conditions": {
                "happened": [
                    {"event": "faction_cult_ritual", "option": "volunteer", "outcome": "big_win"}
                ],
                "not_happened": [
                    {
                        "event": "faction_high_acolyte",
                        "option": "hand_back_the_hood",
                        "outcome": "win",
                    }
                ],
            },
            "checks": {"happiness": 1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["ascent_unremarkable"]},
            "failure_sets": {"flags": ["ascent_showy"]},
            "critical_success": "Without the hood nobody recognises you, not even the elders, who ask you to wait outside. Perfect marks.",
            "success": "You sit at the back with flat hair, being no one in particular. You pass.",
            "mild_success": "Someone says 'aren't you...' and you say you don't think so. You pass.",
            "mild_failure": "You keep reaching to straighten a hood that isn't there.",
            "failure": "You mention, twice, that you're not wearing your hood. That rather spoils it.",
            "critical_failure": "You carry the hood in on a cushion to show everyone you've taken it off.",
        },
    ],
}
