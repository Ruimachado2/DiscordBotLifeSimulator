# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_hench_clumsy [henchperson/after_hench_clumsy.py]: wrap_them_in_bubble_wrap on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The henchperson (engine/henchperson.py) isn't very good at falling.

EVENT = {
    "id": "hench_clumsy",
    "title": "{hench} Fell Over Something That Wasn't There",
    "description": (
        "{hench} is meant to be good at taking the fall, but today they took it "
        "down the stairs, into the recycling and through a hedge, and nothing had "
        "even gone wrong yet. They're lying on the lawn, waving.\n\n"
        "'I'm fine,' says {hench}, to a garden gnome."
    ),
    "conditions": {"flags": ["has_henchperson"]},
    "options": [
        {
            "text_variants": [
                {
                    "conditions": {"experiences": ["juggling"]},
                    "success": "You teach {hench} to juggle first, to sort out the balance. It works, and {hench} has never been prouder. More loyal.",
                    "failure": "You start them on juggling. {hench} takes the fall for all three balls. Less loyal.",
                }
            ],
            "label": "Train them yourself",
            "description": "Falling properly is a skill. You'll teach it, on cushions.",
            "critical_success": "After an afternoon on the cushions, {hench} can fall down a staircase like a leaf on the wind. You're both oddly fitter. Much more loyal.",
            "success": "{hench} learns to tuck and roll. You learn too, by accident. More loyal.",
            "mild_success": "{hench} gets the hang of rolling, mostly to the left. More loyal.",
            "mild_failure": "You demonstrate a fall and get it wrong. {hench} laughs until they cry. Less loyal, and you're bruised.",
            "failure": "You both fall off the sofa at the same time and argue about whose fault it was. Less loyal.",
            "critical_failure": "You demonstrate a dive roll into the hedge and stay there for an hour. {hench} takes photos. Less loyal.",
            "checks": {"health": 1, "fitness": 1},
            "effects": {"health": "+S", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
            "sets": {"flags": ["hench_loyalty_up"]},
            "failure_sets": {"flags": ["hench_loyalty_down"]},
        },
        {
            "label": "Send them to henching school",
            "description": "There's an evening course at the college. It has a minibus.",
            "critical_success": "{hench} comes top of the class and is given a small trophy shaped like someone falling over. They dedicate it to you. More loyal.",
            "success": "{hench} passes with a merit and comes back with a certificate and a new confidence. More loyal.",
            "mild_success": "{hench} scrapes a pass. The certificate is laminated anyway. More loyal.",
            "mild_failure": "{hench} spends the course flirting with the instructor and learns nothing. Less loyal to you, more loyal to them.",
            "failure": "{hench} drops out after the first night and keeps the minibus money. Less loyal.",
            "critical_failure": "{hench} is expelled for falling on the headmaster. They blame your references. Less loyal.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["hench_loyalty_up"]},
            "failure_sets": {"flags": ["hench_loyalty_down"]},
        },
        {
            "label": "Wrap them in bubble wrap",
            "description": "Cheap, quick, and very satisfying to poke.",
            "critical_success": "{hench} looks ridiculous and bounces off everything unharmed. They love it. The neighbours love it.",
            "success": "{hench} pops a bit when they walk, but they stop getting hurt. Everyone is calmer.",
            "mild_success": "The bubble wrap works until {hench} sits down. Then it's very loud.",
            "mild_failure": "{hench} overheats inside the bubble wrap and has to be unrolled like a carpet.",
            "failure": "{hench} pops so loudly on the bus that everyone ducks. They're banned from the bus.",
            "critical_failure": "{hench} rolls down the hill in their bubble wrap and into the duck pond. They float, and they look very betrayed.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Let them go, gently",
            "description": "Some people just aren't meant to fall for a living.",
            "critical_success": "{hench} takes it well and becomes a stunt double for a soap opera. They send you a signed photo. No more wages.",
            "success": "{hench} hands in their helmet and leaves with dignity, tripping only once on the step. No more wages.",
            "mild_success": "{hench} leaves, but falls over the gate on the way out. You wave. No more wages.",
            "mild_failure": "{hench} leaves in tears and tells everyone you sacked them for being hurt.",
            "failure": "{hench} leaves and trips on purpose outside your house so the neighbours think you pushed them.",
            "critical_failure": "{hench} leaves, falls into a skip, and sues. You settle out of court. It's not cheap.",
            "checks": {"social": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S", "money": "-S"},
            "standing": {"failure": {"neighbours": "-1"}},
            "critical_failure_effects": {"money": "-M"},
            "sets": {"flags": ["-has_henchperson"]},
            "failure_sets": {"flags": ["-has_henchperson"]},
        },
    ],
}
