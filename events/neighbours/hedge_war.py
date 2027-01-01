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
        "Your neighbour Clive has trimmed the hedge between your gardens "
        "into a giant topiary of you. Picking your nose. It is extremely "
        "detailed and visible from the main road.\n\n"
        "Clive is watching from his window, sipping tea, waiting to see "
        "what you'll do."
    ),
    "options": [
        {
            "label": "Retaliate with topiary",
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
                    "success": "Your pruning leaflet is read on another planet, and it shows. Your majestic Clive falling into a pond draws tourists and a council award.",
                    "failure": "You follow your own pruning leaflet, step by step. The result is a hedge potato. Clive falls off his chair.",
                },
            ],
            "description": "Two can play at hedge art.",
            "critical_success": "Your topiary Clive is so lifelike it wins a national gardening prize. Clive, defeated and secretly flattered, asks you for lessons.",
            "success": "You sculpt your side into a majestic Clive falling into a pond. Tourists start visiting. The council gives you both an award.",
            "mild_success": "Your hedge Clive looks great from the garden, but from the road it looks like a giant broccoli. Half the street gets the joke, which is enough.",
            "mild_failure": "Your topiary is decent, but a gust of wind gives it a wonky lean. Clive says it looks drunk. Clive is not wrong.",
            "failure": "You slip with the shears and turn your half into what can only be described as a hedge potato. Clive laughs so hard he falls off his chair.",
            "critical_failure": "You get carried away with the electric shears and trim the very ladder you're standing on. You land head first in Clive's topiary, and that's your lot.",
            "checks": {"intelligence": 1, "health": 1},
            "effects": {"happiness": "+L", "social": "+M", "stress": "+XS"},
            "standing": {"success": {"council": "+1"}},
            "deadly": "Trimmed their own ladder while carving a hedge",
        },
        {
            "label": "Invite Clive round for tea",
            "description": "Kill him with kindness.",
            "critical_success": "Clive turns out to be wonderful company. By the third pot you've planned a joint hedge exhibition, and Clive cries happy tears into a custard cream.",
            "success": "Over biscuits, you discover Clive just wanted someone to admire his hedge work. You become good friends. He trims the topiary into a nicer version of you.",
            "mild_success": "Clive enjoys the tea and agrees to soften the topiary. Hedge you is still picking its nose, but now it's also holding a lovely bouquet.",
            "mild_failure": "Clive stays for six hours, talks only about mulch and leaves without apologising. The topiary stays exactly as it was.",
            "failure": "Clive accepts, eats every biscuit you own, and leaves without a word. The next morning the hedge you is also wearing a clown nose.",
            "critical_failure": "Clive takes the invitation as a surrender and plants a flag in your lawn. By morning there are three more topiaries of you, all mid-sneeze.",
            "checks": {"social": 1},
            "effects": {"social": "+L", "stress": "-M"},
        },
        {
            "label": "Escalate to the residents' committee",
            "description": "Paperwork. Minutes. Motions.",
            "critical_success": "Your speech is so stirring the committee bans nose-picking topiary for ever and makes you chair. Clive is ordered to plant a rose garden by way of apology.",
            "success": "You give a stirring speech at the committee meeting. The hedge is ruled 'defamatory shrubbery' and Clive must replant.",
            "mild_success": "The committee rules in your favour, but Clive only has to add a hanky. Hedge you now picks its nose more politely.",
            "mild_failure": "The committee adjourns to consider the matter. Eight months later it is still considering it, and the hedge has grown a moustache.",
            "failure": "The committee is just Clive in four different hats. The motion is rejected, and you are fined for 'excessive complaining'.",
            "critical_failure": "The committee rules against you and orders a second topiary, of you losing the hearing. Clive volunteers to sculpt it personally.",
            "checks": {"intelligence": 1, "social": 1},
            "money_lost": {"failure": "-S"},
            "effects": {"stress": "-M", "happiness": "+M"},
        },
        {
            "label": "Lean into it",
            "description": "Pose next to it. Sell tickets.",
            "critical_success": "The hedge becomes the town's top attraction. You sell postcards, fridge magnets and a 'pick your own nose' selfie frame. Clive begs for a cut.",
            "success": "You set up a selfie stand beside the hedge. People queue round the block. You make a tidy profit and Clive is furious.",
            "mild_success": "The selfie stand does a modest trade, mostly to people who think you're the hedge's understudy. A little money, a lot of small talk.",
            "mild_failure": "You charge a pound a photo and make four pounds. Then a pigeon perches on the hedge's nose and steals your entire audience.",
            "failure": "Your face becomes a local meme overnight. A school class visits on a field trip. The teacher points at the nose bit specifically.",
            "critical_failure": "A tour coach stops for photos and blocks the road for three hours. The council fines you for running an unlicensed attraction. Clive photographs you paying it.",
            "checks": {"happiness": 1, "stress": -1},
            "effects": {"money": "+S", "happiness": "+M"},
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Send Margaret to have a word",
            "description": "She owes you for listening.",
            "critical_failure": "Margaret takes Clive's side and they trim a second you, this one scratching.",
            "failure": "Margaret gets onto drains with Clive for three hours and forgets the hedge.",
            "mild_failure": "Margaret gets him to take a bit off the nose.",
            "mild_success": "Clive trims it into a plain ball, muttering.",
            "success": "Margaret fixes Clive with a look and a trowel. The hedge is a lovely heart by teatime.",
            "critical_success": "Margaret and Clive take a shine to each other over the hedge, and you get all the credit.",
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
