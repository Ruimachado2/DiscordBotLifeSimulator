# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   neighbour_garden_rocket [neighbours/garden_rocket.py]: run_mission_control on a win (in 10 to 25 days)
# --- End of story links ---

# Dolores builds a bigger rocket and asks for her old mission controller.

EVENT = {
    "id": "neighbour_second_rocket",
    "title": "Mission Control, Again",
    "after": {
        "event": "neighbour_garden_rocket",
        "option": "run_mission_control",
        "outcome": "win",
        "in_days": [
            10,
            25,
        ],
    },
    "description": "Dolores is at the fence with a new big plastic sheet covering something behind her. This one is bigger. 'Last time was a practice,' she says, and hands you your old clipboard, now covered in plastic. 'This time we're going for the Moon, and I only trust your countdown.'",
    "options": [
        {
            "label": "Count her down to the Moon",
            "description": "Ten, nine, you know the rest.",
            "critical_failure": "You sneeze on 'five' and she launches sideways through your bathroom.",
            "failure": "The rocket rises, changes its mind and sits back down on her greenhouse.",
            "mild_failure": "She only gets as far as the top of the church and has to be rescued.",
            "mild_success": "She clears the clouds and radios to say it's chilly.",
            "success": "A flawless launch. Dolores waves from very high up and lands in time for supper.",
            "critical_success": "She reaches the Moon, plants a bin lid and names a crater after you. The papers pay for your story.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+L",
                "money": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Insist on a safety inspection",
            "description": "With a torch and a clipboard.",
            "critical_failure": "You lean on the wrong lever. It's you who goes up, clipboard and all, and you don't come down. Dolores marks the inspection 'failed'.",
            "failure": "You find forty faults. She blames you for all of them.",
            "mild_failure": "You find a sock in the engine and she says that's structural.",
            "mild_success": "You tighten a few things. She grumbles, but it flies better for it.",
            "success": "You catch a loose washing drum that would have taken out the street. She's very grateful.",
            "critical_success": "Your report is so good that a real space agency sends you a mug and a cheque.",
            "money_gained": {"critical_success": "+S"},
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+XS",
                "health": "-S",
            },
            "deadly": "Inspected the wrong lever and left for the Moon without a coat",
        },
        {
            "label": "Talk her into a kite instead",
            "description": "Less space, more string.",
            "critical_failure": "The kite is forty metres too. It takes her off, and your shed with her.",
            "failure": "She says you've become a coward. The street agrees.",
            "mild_failure": "She flies the kite once, sighs and goes back to the tarpaulin.",
            "mild_success": "A nice afternoon in the park with a large kite.",
            "success": "She loves it. You both lie on the grass and watch it until teatime.",
            "critical_success": "The kite catches a passing weather balloon full of lost post, and there's a reward.",
            "money_gained": {"critical_success": "+S"},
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
        },
    ],
    "once": True,
}
