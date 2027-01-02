# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   cast_baker_borrowing [cast/baker_borrowing.py]: find_her_what_she_needs, offer_to_help_bake_it on a win (in 2 to 7 days)
# --- End of story links ---

# The alarming sponge from number 14 is finished and needs moving.

EVENT = {
    "id": "cast_baker_the_sponge",
    "title": "The Sponge Needs Moving",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {
        "cast": {
            "baker": "met",
        },
        "not_happened": [
            {
                "event": "war_hostage",
                "within_days": 3,
            },
        ],
    },
    "after": [
        {
            "event": "cast_baker_borrowing",
            "option": "find_her_what_she_needs",
            "outcome": "win",
            "in_days": [
                2,
                7,
            ],
        },
        {
            "event": "cast_baker_borrowing",
            "option": "offer_to_help_bake_it",
            "outcome": "win",
            "in_days": [
                2,
                7,
            ],
        },
    ],
    "once": True,
    "description": "{baker} is back, covered in flour up to her eyebrows. 'Remember my sponge?' she says. 'The big one's done. It's going to the village hall and it won't go through my door. You're helping now.'",
    "options": [
        {
            "label": "Carry one end",
            "description": "Bend your knees. Don't breathe on the icing.",
            "critical_success": "You bring it in without a crumb lost. The judges stand up. {baker} gives you the rosette and insists you keep the prize money.",
            "success": "It arrives whole, to applause, and you get a slab to take home.",
            "mild_success": "It arrives with a slight lean.",
            "mild_failure": "You walk into a bollard, and there's a face print in the side.",
            "failure": "The middle gives way outside the chip shop.",
            "critical_failure": "You drop your end. She says nothing, which is new, and sends you the bill for the eggs.",
            "checks": {
                "fitness": 1,
            },
            "critical_success_effects": {"money": 200},
            "effects": {
                "fitness": "+S",
                "social": "+M",
            },
            "failure_effects": {
                "health": -15,
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "sets": {
                "cast": {
                    "baker": "+2",
                },
            },
            "failure_sets": {
                "cast": {
                    "baker": "-1",
                },
            },
        },
        {
            "label": "Take the door frame off",
            "description": "Move the house, not the cake.",
            "critical_success": "The frame comes away like a dream and goes back better than before. She tells everyone you're a marvel.",
            "success": "Door off, sponge out, door on. Very neat.",
            "mild_success": "The door goes back a bit crooked.",
            "mild_failure": "You find out that the door frame was holding up part of the house.",
            "failure": "The sponge gets through. The door never does again.",
            "critical_failure": "You take out the frame, the little window above it and the top of the sponge.",
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "hard",
            "effects": {
                "intelligence": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": 20,
            },
            "money_lost": {
                "critical_failure": "-M",
            },
            "sets": {
                "cast": {
                    "baker": "+1",
                },
            },
            "failure_sets": {
                "cast": {
                    "baker": "-1",
                },
            },
        },
        {
            "label": "Suggest the hall comes to the sponge",
            "description": "Invite everyone round.",
            "critical_success": "The whole street queues at her window with plates. It's the best village show ever held on a doorstep.",
            "success": "The judges trot over. It's a lovely afternoon.",
            "mild_success": "A few come. The sponge is largely intact at teatime.",
            "mild_failure": "Only {baker} and you turn up, and you're expected to eat accordingly.",
            "failure": "The judges say it's against the rules. She looks at you.",
            "critical_failure": "A swarm of wasps accepts the invitation first.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "cast": {
                    "baker": "+1",
                },
            },
            "failure_sets": {
                "cast": {
                    "baker": "-1",
                },
            },
        },
    ],
}
