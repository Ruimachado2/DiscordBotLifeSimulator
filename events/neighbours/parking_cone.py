# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_neighbour_parking_cone [neighbours/after_neighbour_parking_cone.py]: put_out_your_own_cone on a loss (in 2 to 8 days)
#   after_neighbour_parking_cone_well [neighbours/after_neighbour_parking_cone_well.py]: put_out_your_own_cone on a win (in 2 to 8 days)
# --- End of story links ---

# The Cone

EVENT = {
    "id": "neighbour_parking_cone",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Cone",
    "description": (
        "A traffic cone has appeared in the road outside your neighbour's house. It sits in the space, upright and orange. "
        "There is no sign on it. There is no permit. It has just been there, quietly claiming ownership of the tarmac.\n\n"
        "Everyone who visits you has parked in that space for four years. The cone has been there for two days."
    ),
    "options": [
        {
            "label": "Move the cone",
            "key": "move_the_cone_and_park",
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "war_street_won",
                        ],
                    },
                    "mild_failure": "Your neighbour says that after the saucer, nobody parks anywhere without asking. He has a point.",
                    "success": "Your neighbour watches, remembers who saw off a flying saucer's parking, and takes the cone indoors.",
                    "failure": "He comes out in slippers: 'First the saucer, now you.' It is a long history of the parking space.",
                },
            ],
            "description": "Public road. Public cone.",
            "critical_success": "You move the cone, and your neighbour, who watches from the window, gives you a slow, solemn nod and takes it away for good.",
            "success": "The cone sits on the pavement like a shrunken traffic warden. Nothing more is said about it.",
            "mild_success": "You move it, and later find that the cone has been put on your doorstep with a small note saying 'noted'.",
            "mild_failure": "The cone comes back, and then another one. The road starts to look like roadworks.",
            "failure": "Your neighbour comes out in slippers to explain, at length, the history of the parking space. It is a very long history.",
            "critical_failure": "They put five cones across your gate overnight and a ticket on your front door. The ticket is handwritten and beautifully laminated.",
            "checks": {"social": 1},
            "effects": {"stress": "+S", "social": "-XS", "happiness": "+XS"},
        },
        {
            "label": "Knock and ask about it",
            "description": "Civil and reasonable.",
            "critical_success": "Your neighbour explains it is for his sister's visit. He gives you a plate of flapjacks and says you can use the space any other time.",
            "success": "The cone is for his hip operation recovery and he offers to move it. You end the chat on first-name terms.",
            "mild_success": "He says it is 'for a friend'. You nod. The friend, you suspect, does not exist.",
            "mild_failure": "He talks about the cone for an hour and you leave knowing a lot about road law and nothing about the cone.",
            "failure": "He says 'what cone?' in a voice that has clearly practised. The door is then closed gently.",
            "critical_failure": "He says the space is 'traditional' and has been in his family for generations. He is not clear on which generations.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+S", "stress": "-XS"},
        },
        {
            "label": "Put out your own cone",
            "text_variants": [
                {
                    "conditions": {"flags": ["war_standoff"]},
                    "success": "Two cones, facing each other. After the standoff with the saucer the street knows how this goes, and someone quietly removes both.",
                    "failure": "Your cone vanishes in the night. After the standoff, you know better than to ask who has it.",
                }
            ],
            "description": "Fight cone with cone.",
            "critical_success": "You put a cone in front of the other cone. Your neighbour is so moved by the symmetry that he comes over to shake your hand.",
            "success": "A second cone appears and the street holds its breath. By morning both cones have vanished and so has the feud.",
            "mild_success": "You buy a cone for a tenner. It looks good in the hall and you do not need to use it.",
            "mild_failure": "Your cone is a bit smaller than his. He gives it a sympathetic look as he passes.",
            "failure": "Your cone is stolen in the night. You find it three roads away with a little hat on.",
            "critical_failure": "The road is now a field of cones. A bus driver has stopped and is sitting in his cab with his head in his hands.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-XS", "stress": "+XS", "happiness": "+XS"},
        },
        {
            "label": "Leave them the space",
            "key": "park_round_the_corner",
            "description": "Walk the long way round it. Be the bigger person.",
            "critical_success": "The walk round the cone becomes a delight. You discover a lovely street, a very pretty cat and a secret bakery.",
            "success": "A pleasant stroll in the fresh air does you good. The cone is forgotten and so is the grievance.",
            "mild_success": "You walk round the cone and say nothing. A small cloud of principle hangs over you.",
            "mild_failure": "The detour is longer than you thought and it starts to rain. The cone, you feel, is laughing.",
            "failure": "You carry the shopping the whole way home and the bag splits at the gate. Every apple takes a different road.",
            "critical_failure": "By the time you reach home your neighbour has put out three more cones, one of them on your doorstep. It is a very big cone.",
            "checks": {"fitness": 1},
            "effects": {"health": "+XS", "stress": "-XS", "happiness": "-XS"},
        },
        {
            "label": "Raise it as council business",
            "description": "You are, after all, a councillor.",
            "critical_success": "You get the whole street proper permits. People actually clap, which has never happened at a council matter.",
            "success": "You explain the rules kindly. The cone goes, and you both keep your dignity.",
            "mild_success": "The matter is referred to a sub-committee, which is you, later.",
            "mild_failure": "He asks if this is what he voted for. You're not sure he did vote.",
            "failure": "The local paper runs 'COUNCILLOR WAGES WAR ON CONE'.",
            "critical_failure": "It emerges that you approved the cone yourself, in a meeting you slept through.",
            "conditions": {"flags": ["elected_councillor"]},
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"social": "-M", "stress": "+S"},
            "standing": {"critical_success": {"council": "+1"}},
        },
        {
            "label": "Rule on the cone",
            "description": "The cone answers to you now.",
            "critical_success": "They move the cone, paint your name on the space and apologise to your visitors.",
            "success": "The cone's lifted without a murmur, and your visitors are back.",
            "mild_success": "The cone moves a yard. That's justice.",
            "mild_failure": "You rule that it may stay on weekdays. No one's sure which are which.",
            "failure": "Your ruling's read, and a second cone appears beside the first.",
            "critical_failure": "You rule that nobody may park there, and you've been parked there all along.",
            "key": "member_cone_by_decree",
            "conditions": {
                "flags": [
                    "member_neighbours",
                ],
            },
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+M",
                "social": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "difficulty": "easy",
        },
    ],
}
