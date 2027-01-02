# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   neighbour_clive_masterpiece [neighbours/clive_masterpiece.py]: invite_clive_round_for_tea on a big win (in 6 to 15 days)
# --- End of story links ---

# The Hedge War

EVENT = {
    "id": "neighbour_hedge_war",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Hedge War",
    "description": (
        "Your neighbour Clive has cut the hedge between your gardens into a giant shape of you. Picking your nose. It is extremely detailed and can be seen from the main road.\n\nClive is watching from his window, sipping tea, waiting to see what you'll do."
    ),
    "options": [
        {
            "label": "Cut a hedge shape back",
            "key": "retaliate_with_topiary",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "home_znarf_hedge",
                                "option": "write_out_pruning_advice",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Your leaflet on cutting hedges is read on another planet, and it shows. You cut a grand Clive falling into a pond. It draws tourists and a council award.",
                    "failure": "You follow your own leaflet on cutting hedges, step by step. The result is a hedge potato. Clive falls off his chair.",
                },
            ],
            "description": "Two can play at hedge art.",
            "critical_success": "Your topiary Clive is so lifelike it wins a national gardening prize. Clive, defeated and secretly flattered, asks you for lessons.",
            "success": "You cut your side into a grand Clive falling into a pond. Tourists start visiting. The council gives you both an award.",
            "mild_success": "Your hedge Clive looks great from the garden, but from the road it looks like a giant broccoli. Half the street gets the joke, which is enough.",
            "mild_failure": "Your hedge shape is good, but a gust of wind makes it lean. Clive says it looks drunk. Clive is not wrong.",
            "failure": "You slip with the shears and turn your half into what can only be described as a hedge potato. Clive laughs so hard he falls off his chair.",
            "critical_failure": "You get carried away with the electric cutters and cut through the very ladder you're standing on. You land head first in Clive's hedge shape, and you die.",
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"happiness": "+L", "social": "+M", "stress": "+XS"},
            "standing": {"success": {"council": "+1"}},
            "deadly": "Trimmed their own ladder while carving a hedge",
        },
        {
            "label": "Invite Clive round for tea",
            "description": "Be so nice he gives up.",
            "critical_success": "Clive turns out to be wonderful company. By the third pot you've planned a hedge show together, and Clive cries happy tears into a biscuit.",
            "success": "Over biscuits, you discover Clive just wanted someone to admire his hedge work. You become good friends. He cuts the hedge into a nicer version of you.",
            "mild_success": "Clive enjoys the tea and agrees to make the hedge kinder. Hedge you is still picking its nose, but now it's also holding a lovely bunch of flowers.",
            "mild_failure": "Clive stays for six hours, talks only about garden soil and leaves without saying sorry. The hedge stays exactly as it was.",
            "failure": "Clive accepts, eats every biscuit you own, and leaves without a word. The next morning the hedge you is also wearing a clown nose.",
            "critical_failure": "Clive thinks the invitation means you give up, and sticks a flag in your lawn. By morning there are three more hedges of you, all about to sneeze.",
            "checks": {"social": 1},
            "effects": {"social": "+L", "stress": "-M"},
        },
        {
            "label": "Take it to the residents' group",
            "key": "escalate_to_the_residents_committee",
            "description": "Forms, meetings and votes.",
            "critical_success": "Your speech is so stirring that the group bans nose-picking hedges for ever and puts you in charge. Clive has to plant a rose garden to say sorry.",
            "success": "You give a stirring speech at the meeting. The hedge is ruled an insult and Clive must plant a new one.",
            "mild_success": "The committee rules in your favour, but Clive only has to add a hanky. Hedge you now picks its nose more politely.",
            "mild_failure": "The group says it needs time to think. Eight months later it is still thinking, and the hedge has grown a moustache.",
            "failure": "The whole group is just Clive in four different hats. They vote no, and you are fined for 'too much complaining'.",
            "critical_failure": "The group decides against you and orders a second hedge shape, of you losing the argument. Clive offers to cut it himself.",
            "checks": {"intelligence": 1, "social": 1},
            "money_lost": {"failure": "-S"},
            "effects": {"stress": "-M", "happiness": "+M"},
        },
        {
            "label": "Make the most of it",
            "key": "lean_into_it",
            "description": "Pose next to it. Sell tickets.",
            "critical_success": "The hedge becomes the town's top attraction. You sell postcards, fridge magnets and a 'pick your own nose' selfie frame. Clive begs for a cut.",
            "success": "You set up a photo spot beside the hedge. People queue round the block. You make a nice profit and Clive is furious.",
            "mild_success": "The photo spot does a little business, mostly with people who think you're the hedge's stand-in. A little money, a lot of small talk.",
            "mild_failure": "You charge a pound a photo and make four pounds. Then a pigeon perches on the hedge's nose and steals your entire audience.",
            "failure": "Everyone in town is sharing jokes about your face. A school class comes on a trip to see it. The teacher points at the nose bit.",
            "critical_failure": "A tour coach stops for photos and blocks the road for three hours. The council fines you for running an unlicensed attraction. Clive photographs you paying it.",
            "checks": {"happiness": 1, "stress": -1},
            "effects": {"money": "+S", "happiness": "+M"},
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Send Margaret to have a word",
            "description": "She owes you for all that listening.",
            "critical_failure": "Margaret takes Clive's side and they trim a second you, this one scratching.",
            "failure": "Margaret gets onto drains with Clive for three hours and forgets the hedge.",
            "mild_failure": "Margaret gets him to take a bit off the nose.",
            "mild_success": "Clive trims it into a plain ball, muttering.",
            "success": "Margaret fixes Clive with a look and a trowel. The hedge is a lovely heart by teatime.",
            "critical_success": "Margaret and Clive start to like each other over the hedge, and you get all the credit.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
            "conditions": {
                "happened": [
                    {
                        "event": "neighbour_fence_chat",
                        "option": "listen_properly",
                        "outcome": "win",
                    },
                ],
            },
        },
    ],
}
