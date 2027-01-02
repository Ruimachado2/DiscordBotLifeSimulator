# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   trip_supplies [roundabout_expedition/trip_supplies.py]: any option (next day)
# Always books:
#   trip_undergrowth [roundabout_expedition/trip_undergrowth.py]: any option (next day)
# --- End of story links ---

# Roundabout expedition, part four: getting on to it. A failure costs
# supplies. Leads to trip_undergrowth.

EVENT = {
    "id": "trip_crossing",
    "title": "Four Lanes",
    "description": "It's six in the morning. Between you and the roundabout are four lanes of people who are late for work.\n\nOn the other side there's a kerb, a sign with an arrow on it and a wall of green. One bus driver catches your eye as he goes past. He shakes his head slowly. Two minutes later he comes round and does it again.",
    "followup_only": True,
    "faction": None,
    "after": {
        "event": "trip_supplies",
    },
    "options": [
        {
            "label": "Run for it",
            "description": "It's only forty feet.",
            "critical_success": "You don't even slow down. Behind you, four lanes of drivers clap with their horns.",
            "success": "You go between a caravan and a hearse, and both of them wave.",
            "mild_success": "You make it, hands on knees, on the right side of the kerb.",
            "mild_failure": "You get over one lane at a time, shouting 'sorry' in each. If you had a bag, it bursts in lane three.",
            "failure": "You make it across on the front of a milk van. Any bag you had drives away with the milk.",
            "critical_failure": "You run for it. The number 9 bus is on time, for once, and hits you.",
            "checks": {
                "fitness": 1,
                "health": 1,
            },
            "effects": {
                "fitness": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "health": -20,
                "stress": "+S",
            },
            "failure_sets": {
                "flags": [
                    "-trip_sandwiches",
                    "-trip_rope",
                ],
            },
            "deadly": "Went round the ring road roundabout one time too many",
        },
        {
            "label": "Walk out with your hand up",
            "description": "Like somebody who has a right to.",
            "critical_success": "All four lanes stop. Somebody salutes. You could have brought a piano.",
            "success": "All four lanes stop dead. It's very quiet. You try to look as if it was always going to work.",
            "mild_success": "Enough of them stop. You nod at each one, as if this were arranged.",
            "mild_failure": "They stop. Then they want to know why. You hand out whatever food you've got until they go.",
            "failure": "A cyclist high-fives your hand at speed. You go across backwards, and any lunch flies off in all directions.",
            "critical_failure": "You hold up your hand, and four hundred people miss a meeting because of you. One of them gets out and confiscates any sandwiches.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+M",
                "health": "-XS",
            },
            "failure_sets": {
                "flags": [
                    "-trip_sandwiches",
                ],
            },
        },
        {
            "label": "Let Pat do it",
            "description": "She's taken a pole out of her sleeve.",
            "conditions": {
                "flags": [
                    "trip_with_stranger",
                ],
            },
            "critical_success": "Pat raises the pole. Lorries stop and bow to her. An old man winds his window down and says 'Miss?'",
            "success": "Pat raises the pole and the ring road falls silent. 'Come along,' she says.",
            "mild_success": "Pat steps out. That's all. She just steps out.",
            "mild_failure": "Pat gets you over, but holds your hand, and somebody you know goes past.",
            "failure": "Pat stops the traffic, and then tells it what she thinks of it. You're there until nine.",
            "critical_failure": "Pat walks out and holds up her pole. Everything stops: the traffic, a train and, briefly, you.",
            "checks": {
                "social": 1,
            },
            "difficulty": "easy",
            "effects": {
                "social": "+S",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Let Bernadette carry you",
            "description": "She's already bending her knees.",
            "conditions": {
                "flags": [
                    "trip_with_bernadette",
                ],
            },
            "critical_success": "Bernadette holds up one hand to the traffic and you in the other. Drivers get out to clap.",
            "success": "Bernadette jogs across with you like a shopping bag. 'You're no weight, pet,' she says.",
            "mild_success": "You go across at shoulder height, with your eyes shut.",
            "mild_failure": "Bernadette stops half-way to help a man with a tyre. You're held over the middle of the road for some time.",
            "failure": "Bernadette carries you across and forgets to put you down. You're a good way into the hedge before you like to mention it.",
            "critical_failure": "Bernadette puts you under one arm and a stalled hatchback under the other. She puts the wrong one down on the roundabout. She has to come back for you.",
            "checks": {
                "fitness": 1,
            },
            "difficulty": "easy",
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Let Mr Pemberton say when",
            "key": "let_mr_pemberton_call_it",
            "description": "He's timed every gap since March.",
            "conditions": {
                "flags": [
                    "trip_with_pemberton",
                ],
            },
            "critical_success": "Mr Pemberton clicks his stopwatch, and there's a gap of four whole minutes. He's been waiting years to show it to somebody.",
            "success": "'Now,' he says, without looking up, and you stroll across an empty road.",
            "mild_success": "'Go on eight,' says Mr Pemberton. You go on eight. It works, more or less.",
            "mild_failure": "You're so long checking the notes that rush hour ends by itself. You walk across, feeling silly.",
            "failure": "His notes are from a Tuesday. It's Wednesday. You get over in four goes.",
            "critical_failure": "'Now,' says Mr Pemberton, about something else entirely. You're across, but your hat isn't.",
            "checks": {
                "intelligence": 1,
            },
            "difficulty": "easy",
            "effects": {
                "intelligence": "+S",
                "stress": "-S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Go under it",
            "description": "There's a drain. There's always a drain.",
            "critical_success": "There's a ladder at the far end, and it's clean, as if it's used. You come out dry.",
            "success": "The drain comes up behind the arrow sign. Somebody's scratched '1983' inside the lid.",
            "mild_success": "It's dark and it's tight, but it goes where drains should.",
            "mild_failure": "You get there, after trying every other way first. Anything you were reading has gone soft.",
            "failure": "It's a very wet drain. Anything on paper is now a sort of porridge.",
            "critical_failure": "You come up in the wrong place, which is the garden centre. You go back down. Your papers turn to mush.",
            "checks": {
                "intelligence": 1,
                "stress": -1,
            },
            "effects": {
                "intelligence": "+M",
            },
            "failure_effects": {
                "health": -15,
                "stress": "+S",
            },
            "failure_sets": {
                "flags": [
                    "-trip_map",
                ],
            },
        },
    ],
}
