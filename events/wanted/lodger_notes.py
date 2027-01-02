# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_wanted_lodger_notes [wanted/after_wanted_lodger_notes.py]: have_it_out_with_the_goose on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The lodger reports to the geese who are hunting the character.

EVENT = {
    "id": "wanted_lodger_notes",
    "faction": "geese",
    "title": "The Lodger Has Been Passing Notes",
    "description": "You find a beakful of notes under the goose's cushion, ready for posting. 'Leaves for the shops at ten. Sleeps on the left. Has bread.' Your lodger has been spying on you for the flock.",
    "weight": 4,
    "conditions": {
        "flags": ["goose_lodger", "wanted_geese"],
    },
    "options": [
        {
            "label": "Swap them for false ones",
            "conduct": "shifty",
            "description": "According to these, you've moved to the coast.",
            "critical_failure": "Your fake notes have a spelling mistake no goose would make. The lodger calls for more geese and eats your pillow.",
            "failure": "It spots the fake and adds a new note about your handwriting.",
            "mild_failure": "The false note goes off. So does the real one, sent by a second route you hadn't found.",
            "mild_success": "The flock sets off for the coast, slowly. You're no longer wanted, unless they read a map.",
            "success": "Forty geese leave for a seaside address that doesn't exist. You're no longer wanted.",
            "critical_success": "The flock decides you were lost at sea and holds a short goodbye service for you. You're no longer wanted.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "sets": {
                "flags": ["-wanted_geese"],
            },
        },
        {
            "label": "Buy its loyalty with good bread",
            "description": "Every spy has a price. This one's is seeded.",
            "critical_failure": "It takes the bread, then tells them exactly where the bread is kept.",
            "failure": "It takes the bread and posts the notes anyway, with crumbs on.",
            "mild_failure": "It wants a better loaf than that, and keeps writing.",
            "mild_success": "It agrees to report only nice things. The flock loses interest.",
            "success": "Your lodger writes that you're a fine person with excellent crusts. The geese call it off.",
            "critical_success": "It's so moved by the sourdough that it goes to argue your case in person. You're no longer wanted.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "money": "-S",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": ["-wanted_geese"],
            },
        },
        {
            "label": "Argue with the goose",
            "key": "have_it_out_with_the_goose",
            "description": "In your own home!",
            "critical_failure": "It wins the argument, the kitchen and your bed for the night.",
            "failure": "It honks until you apologise to it.",
            "mild_failure": "It looks at you, looks at the notes and adds one: 'Shouts.'",
            "mild_success": "It sulks and stops writing for now. The flock is still out there.",
            "success": "It's so ashamed that it tears them all up. The flock is still out there, but knows nothing new.",
            "critical_success": "It weeps, eats every note and makes you a cup of tea. The flock is still out there, but you've got an ally in the house.",
            "checks": {
                "health": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "critical_failure_effects": {"stress": 30},
        },
    ],
}
