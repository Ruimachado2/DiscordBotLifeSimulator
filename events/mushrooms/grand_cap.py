# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   shroom_elbow_wedding [mushrooms/elbow_wedding.py]: any option (next day)
# --- End of story links ---

# The finale. Every option goes home, win or lose; a success opens the
# third eye. The two favour options need the flags the earlier cards give.

TIDY = ["met_the_grand_cap", "-shroom_teaspoon_owes", "-shroom_wedding_favour"]
HOME = {"place": "home", "flags": TIDY}
HOME_WISER = {"place": "home", "flags": [*TIDY, "third_eye"]}

EVENT = {
    "id": "shroom_grand_cap",
    "title": "His Dampness, the Grand Cap",
    "place": "toadstool_dream",
    "followup_only": True,
    "description": (
        "The Grand Cap is a mushroom the size of a town hall, wearing a mayor's chain made of conkers. His voice comes up through your feet.\n\n'SO,' he says. 'YOU WISH TO GO HOME. NOBODY LEAVES WITHOUT TELLING ME SOMETHING I DO NOT KNOW.' He waits. He has been damp for a thousand years and can wait much longer."
    ),
    "options": [
        {
            "label": "Tell him about bin day",
            "description": "He can't possibly know which week it is.",
            "critical_success": "'EVERY OTHER WEEK?' The Grand Cap is completely amazed. To thank you, he opens a third eye in your mind and sends you home.",
            "success": "He takes notes, grows thoughtful and lets you go, with your mind a little wider than before.",
            "mild_success": "He half follows it. You're sent home with a third eye that opens a crack.",
            "mild_failure": "He already knew. He knows about the bank holidays too. You're sneezed home.",
            "failure": "He falls asleep. You tiptoe out of the dream and wake up with a crick in your neck.",
            "critical_failure": "You get the week wrong. He corrects you for what feels like a year, then spits you home.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+L"},
            "failure_effects": {"stress": "+M"},
            "sets": HOME_WISER,
            "failure_sets": HOME,
        },
        {
            "label": "Tell him something true about yourself",
            "description": "Something you've never said out loud.",
            "critical_success": "He's quiet for a long time, then says nobody has ever told him anything so good. You go home seeing everything a bit more clearly.",
            "success": "'I DID NOT KNOW THAT,' he says gently, and lets you go with a lighter heart and a wider mind.",
            "mild_success": "He nods. It was quite a small truth, but it opens something a crack, and you're home.",
            "mild_failure": "'EVERYONE KNOWS THAT,' he booms, and you wake up a bit hurt.",
            "failure": "He repeats it to the whole court. You wake up with your face burning.",
            "critical_failure": "He puts it on a banner. You wake up mid-shout, clinging to a root.",
            "checks": {"stress": -1},
            "effects": {"happiness": "+L", "stress": "-L"},
            "failure_effects": {"happiness": "-M"},
            "sets": HOME_WISER,
            "failure_sets": HOME,
        },
        {
            "label": "Send Mr Teaspoon in to talk",
            "description": "He owes you. He can talk for hours.",
            "conditions": {"flags": ["shroom_teaspoon_owes"]},
            "difficulty": "easy",
            "critical_success": "Mr Teaspoon describes his knees until the Grand Cap begs for mercy and grants you everything, third eye included.",
            "success": "The Grand Cap learns more about custard than he thought possible, and waves you home enlightened.",
            "mild_success": "It takes all afternoon, but it works, more or less. You go home.",
            "mild_failure": "Mr Teaspoon gets shy. You go home the ordinary way, by being coughed on.",
            "failure": "Mr Teaspoon and the Grand Cap get on famously and forget about you. You let yourself out.",
            "critical_failure": "Mr Teaspoon says you were the one who scrambled the river. You're thrown home.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": HOME_WISER,
            "failure_sets": HOME,
        },
        {
            "label": "Give him the wedding present",
            "key": "present_the_wedding_favour",
            "description": "It's a sugared almond. It's still ticking.",
            "conditions": {"flags": ["shroom_wedding_favour"]},
            "difficulty": "easy",
            "critical_success": "'I WAS NOT INVITED,' he says, deeply moved to have the almond. He gives you the run of your own mind and a gentle lift home.",
            "success": "He accepts the almond with great dignity and opens your third eye in return.",
            "mild_success": "He sucks the almond thoughtfully. It'll do. Home you go.",
            "mild_failure": "He's allergic. One enormous sneeze and you're home.",
            "failure": "He asks why he wasn't invited. You're sent home while he sulks.",
            "critical_failure": "The almond goes off like an alarm clock. So do you, wide awake, face in the leaves.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "sets": HOME_WISER,
            "failure_sets": HOME,
        },
    ],
}
