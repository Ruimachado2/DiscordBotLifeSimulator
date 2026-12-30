# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_conduct_kind_doorstep [conduct/after_conduct_kind_doorstep.py]: find_trevor_and_thank_him on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# People know what they're like (known_kind, engine/conduct.py).

EVENT = {
    "id": "conduct_kind_doorstep",
    "weight": 2,
    "once": True,
    "conditions": {"flags": ["known_kind"]},
    "title": "Someone's Left You Something",
    "description": "There's **a shed** on your doorstep. A whole one. The note says, 'For being good to our Trevor.' You don't remember a Trevor. Behind it there's a pie, a pair of knitted elbows and a smaller shed.",
    "options": [
        {
            "label": "Find Trevor and thank him",
            "description": "He can't be hard to find.",
            "conduct": "kind",
            "critical_success": "You find him. He's a heron. You had once moved a bucket for him. You sit by the canal together and neither of you says a word, and it's the best afternoon you've had for years.",
            "success": "Trevor's ninety and you once let him go in front of you at the post office. He's told everybody. He's still telling them.",
            "mild_success": "You find a Trevor. It's not the right one, but he's thrilled, and you have a cup of tea.",
            "mild_failure": "There are eleven Trevors. They've all heard of you. None of them did the shed.",
            "failure": "You knock on doors until dark. A shed turns up on every doorstep you've knocked at. You think you've made it worse.",
            "critical_failure": "You find Trevor. He'd wanted it to be a secret. He takes back the elbows.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"stress": "+S", "happiness": "-S"},
        },
        {
            "label": "Pass it all on",
            "description": "Somebody'll need a shed.",
            "conduct": "kind",
            "critical_success": "You give the lot away by lunchtime. By evening there's a bigger shed on your step. You begin to see how this works, and you leave the door open.",
            "success": "The shed goes to a family of six and the pie to a man on a bench. He'd been having a terrible day until the pie.",
            "mild_success": "You give away the elbows. It's a start. Someone's arms are very happy.",
            "mild_failure": "Nobody wants a shed. They all want to know about the other shed.",
            "failure": "You give it to two people by mistake. They're both very nice about it, at length, on your step.",
            "critical_failure": "You give away the smaller shed. It was somebody's house. They're very small, and they're very cross.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
            "choice_sets": {"rep": {"neighbours": "+2"}},
        },
        {
            "label": "Sell the sheds, eat the pie",
            "description": "Trevor would want you to.",
            "conduct": "selfish",
            "critical_success": "You sell both by noon, to a man who collects them. The pie's magnificent. You find a coin in it and decide not to ask.",
            "success": "The big one goes for a good price, and nobody saw. You think nobody saw.",
            "mild_success": "You get a fair bit for the small shed. The big one follows you home.",
            "mild_failure": "The buyer's called Trevor. You knock something off.",
            "failure": "The buyer reads the note. He puts his money away, folds it back up and tucks it into your top pocket.",
            "critical_failure": "It's in the local paper by Friday: 'SOLD: OUR TREVOR'S SHED'. There's a photograph of Trevor. He's looking at the ground.",
            "checks": {"social": 1},
            "effects": {"money": "+L"},
            "money_gained": {"mild_failure": "+S"},
            "failure_effects": {"happiness": "-M", "social": "-M"},
            "failure_sets": {"rep": {"neighbours": "-2"}},
        },
    ],
}
