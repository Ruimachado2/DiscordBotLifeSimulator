# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_rebel_roof_party [adolescence/after_rebel_roof_party.py]: get_everyone_off_the_roof on a loss (in 2 to 8 days)
#   after_rebel_roof_party_well [adolescence/after_rebel_roof_party_well.py]: get_everyone_off_the_roof on a win (in 2 to 8 days)
# --- End of story links ---

# The Party on the Roof

EVENT = {
    "id": "rebel_roof_party",
    "stages": ["teen", "young_adult"],
    "title": "The Party on the Roof",
    "description": (
        "Somebody's parents are away, and the party has spread from the house to the garden and from the garden to the roof of the house, which has only one floor. People are dancing up there. Someone is calling for the worm.\n\nThey're looking at you. Everyone knows you can do the worm."
    ),
    "options": [
        {
            "label": "Do the worm on the roof",
            "description": "Everyone wants to see it.",
            "critical_success": "The most perfect worm the town has ever seen. People cheer from the street. A neighbour sends up a prize (a garden gnome).",
            "success": "A beautiful worm along the top of the roof. People carry you on their shoulders (carefully).",
            "mild_success": "Half a worm. Then you get stuck on the chimney, but you act as if you meant to.",
            "mild_failure": "You worm straight into the gutter and spend ten minutes being untangled.",
            "failure": "You worm right off the edge into the hedge. The crowd is not sure whether to clap.",
            "critical_failure": "The worm keeps going, past the edge of the roof, past the hedge, past caring.",
            "checks": {"fitness": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+L"},
            "failure_effects": {"health": -30},
            "standing": {"critical_success": {"neighbours": "+1"}},
            "deadly": "Did the worm off a bungalow roof",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "school_interpretive_assembly",
                                "option": "give_it_everything",
                            }
                        ]
                    },
                    "success": "Your punctuality dance, now with added worm, on roof tiles. The crowd knows art when it sees it.",
                    "mild_success": "Somebody shouts 'do the assembly one!' halfway along, and you nearly oblige.",
                    "failure": "You add a move from the school assembly dance, which was never meant for a sloping roof. Into the hedge.",
                }
            ],
        },
        {
            "label": "Do the worm on the lawn",
            "description": "Same worm. Much less falling.",
            "critical_success": "The lawn worm is so good the roof crowd climbs down to watch. You've moved the whole party.",
            "success": "A solid worm on soft grass. Good, safe fun.",
            "mild_success": "A decent worm, but now you've got grass stains everywhere.",
            "mild_failure": "The lawn was just watered. You're a mud worm now.",
            "failure": "You worm into a hidden garden ornament. It's a hedgehog made of spikes.",
            "critical_failure": "You worm through a sprinkler, a bed of roses and the pond. The roof crowd films everything.",
            "checks": {"fitness": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Get everyone off the roof",
            "description": "Somebody has to be the grown-up.",
            "critical_success": "You calmly guide everyone down, then the roof caves in where they were all dancing. You're a hero.",
            "success": "Everyone comes down grumbling, then thanks you once they see the cracked tiles.",
            "mild_success": "Most come down. One boy stays up there all night, singing.",
            "mild_failure": "Everyone calls you a party spoiler and goes back up.",
            "failure": "You climb up to make the speech and can't get back down. The fire brigade are lovely about it.",
            "critical_failure": "The owner's parents come home just as you're shouting 'everyone off my roof'. They think it's your party.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "social": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Sneak home early",
            "description": "Your bed is calling, and it's less likely to fall down.",
            "critical_success": "You leave just before the police arrive and hear the whole story the next day, with none of the trouble.",
            "success": "A quiet walk home under the stars. Very peaceful.",
            "mild_success": "You get home fine, but miss the bit everyone talks about for months.",
            "mild_failure": "You walk home in the rain, and the night bus drives past you.",
            "failure": "You get lost and end up at the same party, from the other side.",
            "critical_failure": "You climb in through the wrong window. It's not your house. It's not anyone's you know.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "health": "+XS"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
