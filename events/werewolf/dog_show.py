# Best in Show
# Nobody votes: the wolf wakes up already entered in a dog show.

EVENT = {
    "id": "wolf_dog_show",
    "forms": ["werewolf"],
    "no_vote": True,
    "weight": 1.5,
    "title": "Best in Show",
    "description": (
        "You come round after a full moon with a rosette pinned to your "
        "fur and a number on your back. You are standing in a ring at the "
        "county dog show.\n\n"
        "A judge in tweed is approaching with a clipboard. Whatever "
        "happens next, the wolf is still in charge."
    ),
    "options": [
        {
            "label": "Trot round the ring",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "pet_best_in_show"}]},
                    "success": "You trot beautifully and come second, behind Duchess the poodle. You know that owner, and that speech.",
                    "failure": "You chase Duchess the poodle across three rings and into the refreshment tent. Her owner has waited for this.",
                },
            ],
            "description": "Head up, tail high.",
            "critical_success": "Best in Show. The judge weeps. You get a silver cup, a lifetime supply of biscuits and your photo in the paper.",
            "success": "You trot beautifully and come second, behind a poodle with a very good agent.",
            "mild_success": "You get a 'highly commended' and a pat on the head. You hate how much you liked the pat.",
            "mild_failure": "You stop halfway round to scratch behind your ear. With your foot. In front of everyone.",
            "failure": "You chase a terrier across three rings and into the refreshment tent.",
            "critical_failure": "You eat the trophy table's display ham, the judge's clipboard and part of the judge's hat. You're banned from the county.",
            "checks": {"health": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"social": "-M", "money": "-S"},
        },
        {
            "label": "Do the agility course",
            "description": "Tunnels. Seesaws. Hoops.",
            "critical_success": "You fly round the course in record time. The crowd chants. A sheepdog salutes you, and you take home the rosette.",
            "success": "A clear round. The crowd goes wild. You have never felt more alive.",
            "mild_success": "You finish, but you get stuck in the tunnel for a bit. The crowd is very supportive.",
            "mild_failure": "You go round the course backwards. Nobody is sure if that counts.",
            "failure": "The seesaw flips you into the hay bales, then into the hay bale tent, then into a pony.",
            "critical_failure_effects": {"health": -20, "social": -20},
            "critical_failure": "You crash through the hoops, the fence and the commentary box, and wake up wearing the microphone.",
            "checks": {"health": 1},
            "effects": {"happiness": "+M", "health": "+S"},
            "failure_effects": {"health": -20},
            "critical_success_sets": {"flags": ["item_show_rosette"]},
        },
        {
            "label": "Sit and stay",
            "description": "Good dog. Very good dog.",
            "critical_success": "You sit so perfectly still that you win Obedience Champion. The trophy looks lovely on the mantelpiece.",
            "success": "You sit. You stay. The judges are impressed. You get a biscuit.",
            "mild_success": "You stay, mostly. A squirrel goes past and you only whimper.",
            "mild_failure": "You sit on the judge's foot. You stay there for some time.",
            "failure": "You lie down and fall asleep in the ring. They carry you out on a wheelbarrow.",
            "critical_failure_effects": {"social": -35},
            "critical_failure": "You fall asleep, change back and wake up a naked human in the middle of the county show.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-L"},
        },
    ],
}
