# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   wolf_brenda_rematch [werewolf/brenda_rematch.py]: challenge_brenda_to_be_alpha on a win (in 4 to 10 days)
# --- End of story links ---

# The Pack Picnic
# The local werewolf pack wants to meet you. There will be sandwiches.

EVENT = {
    "id": "wolf_pack_picnic",
    "forms": ["werewolf"],
    "title": "The Pack Picnic",
    "description": (
        "A handwritten card arrives: 'You are invited to the Annual "
        "Woodland Pack Picnic. Bring a plate. No silver.'\n\n"
        "At the clearing there are blankets, scotch eggs and twelve very "
        "hairy people sniffing each other politely. The alpha is a "
        "retired dinner lady called Brenda."
    ),
    "options": [
        {
            "label": "Mingle and make friends",
            "description": "Sniff, smile, eat a scotch egg.",
            "critical_success": "The pack adopts you on the spot. You get a group chat, a pack name and an invite to every birthday.",
            "success": "You make lots of new friends who understand you completely. It feels like coming home.",
            "mild_success": "You get on well with most of them, but Colin keeps telling you about his allotment.",
            "mild_failure": "You bring a cheese plate. Cheese is apparently an insult to the pack. Long story.",
            "failure": "You sniff the wrong person in the wrong place. The picnic goes quiet.",
            "critical_failure_effects": {"social": -25},
            "critical_failure": "You accidentally eat Brenda's prize pork pie. The pack chases you out of the woods.",
            "text_variants": [
                {
                    "conditions": {"cast": {"neighbour": "met"}},
                    "success": "{neighbour} is there, very hairy, holding a flask. So that's why they're always at the window. You become firm friends.",
                    "mild_failure": "{neighbour} is there and tells the whole pack about your bins.",
                    "failure": "You sniff {neighbour} in the wrong place. The picnic goes quiet, and the street will hear of it.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "camp_folding_chair_elders",
                                "option": "set_down_your_chair",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "You bring your folding chair. The older wolves move over to make room at once. You're in.",
                    "failure": "You set your folding chair down in Old Somebody's spot. It's an elder thing and a wolf thing. The picnic goes quiet.",
                },
            ],
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Challenge Brenda to be alpha",
            "description": "Somebody has to lead the pack. Why not you?",
            "critical_success": "You defeat Brenda in a dramatic tug-of-war. She bows, hands you her whistle and becomes your loyal deputy.",
            "success": "You win the challenge and become alpha. The pack respects you. Brenda sulks behind the scotch eggs.",
            "mild_success": "You draw with Brenda. You're made joint alpha and have to share the whistle.",
            "mild_failure": "Brenda pins you in seconds. She's done this before. She lets you keep a little dignity.",
            "failure": "Brenda throws you into the river. The whole pack watches you float away.",
            "critical_failure": "Brenda's Pomeranian joins in. You did not expect the Pomeranian. Nobody ever does.",
            "checks": {"health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M", "stress": "+S"},
            "failure_effects": {"health": -30, "social": "-S"},
            "deadly": "Lost a fight to be leader to a retired dinner lady and her little dog",
        },
        {
            "label": "Play fetch with the youngsters",
            "description": "There's a frisbee. You can't resist.",
            "critical_success": "You catch the frisbee in mid-air, twice, backwards. The young wolves call you a legend.",
            "success": "A wonderful afternoon of running about. You're exhausted and happier than you've been in ages.",
            "mild_success": "You have fun, but you chase the frisbee into a bramble bush. Twice.",
            "mild_failure": "You fetch the frisbee and refuse to give it back. The youngsters are upset.",
            "failure": "You run into a tree after the frisbee. The youngsters laugh for an hour.",
            "critical_failure": "You chase the frisbee into a bog, then a bigger bog. The pack has to form a chain to pull you out.",
            "checks": {"health": 1},
            "effects": {"happiness": "+M", "health": "+S", "stress": "-S"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Make an excuse and stay home",
            "description": "Picnics are tiring. So are packs.",
            "critical_success": "You have a lovely quiet night in, and the pack sends you a box of leftovers. Best of both worlds.",
            "success": "You stay home and eat a whole roast chicken. No regrets.",
            "mild_success": "You stay home, but you can hear them howling happily in the woods. You feel a bit left out.",
            "mild_failure": "The pack thinks you're rude. Brenda leaves a very sulky scotch egg on your doorstep.",
            "failure": "The pack decides you're a 'lone wolf'. You get no more invitations for a long time.",
            "critical_failure": "The whole pack turns up at your house to 'check on you'. They stay for three days and eat everything.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-M", "money": "-S"},
        },
        {
            "label": "Say you're the Generous Camper",
            "description": "The label said so.",
            "critical_success": "Brenda rises to her feet. The whole pack applauds, and you're given the seat of honour and the last scotch egg.",
            "success": "A happy howl goes round. Anyone who feeds a stranger is a friend here.",
            "mild_success": "One of them remembers. He's very shy about the paw print.",
            "mild_failure": "They ask where the sausages are this time.",
            "failure": "Brenda says anyone can claim to be a camper.",
            "critical_failure": "Twelve hungry faces think you've brought more. You haven't.",
            "conditions": {"happened": [{"event": "post_sausage_parcel"}]},
            "checks": {"social": 1},
            "effects": {"social": "+L", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
