# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   admin_dog_walker_returns [bureaucracy/dog_walker_returns.py]: make_the_council_walk_you on a win (in 4 to 12 days)
# --- End of story links ---

# Licensed as a Dog

EVENT = {
    "id": "admin_licensed_as_dog",
    "title": "Licensed as a Dog",
    "description": (
        "Due to a clerical error at the council, you have been registered "
        "as a dog. A shiny tag arrives in the post with your name and the "
        "words 'GOOD BOY/GIRL (PROVISIONAL)'.\n\n"
        "You're now legally required to be walked twice a day, and the "
        "letter warns that you're due your booster jabs."
    ),
    "stages": ["teen", "young_adult"],
    "options": [
        {
            "label": "Appeal to the council",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "admin_deed_poll_mix_up"}]},
                    "success": "You bring your folder of name-change papers, because the council has made typing mistakes with you before. Three minutes later you're officially human.",
                    "failure": "The panel finds a note about Gerald in your file and concludes that is very much a dog's name.",
                }
            ],
            "description": "Bring evidence you're a person. A passport. Thumbs.",
            "critical_success": "The appeal panel apologises, restores you as human and lets you keep the tag as a souvenir. You get a free dog biscuit anyway.",
            "success": "After showing your thumbs to a panel of three, you're officially human again.",
            "mild_success": "You're re-registered as 'mostly human, some dog'. You're still allowed in the park off the lead.",
            "mild_failure": "The panel asks you to sit. You sit. Instinct, or nerves. They mark you down as 'very good dog'.",
            "failure": "The panel rules that only a dog would try this hard to prove it isn't one. Your licence is upgraded.",
            "critical_failure": "You're re-classified as a cat. The paperwork for cats is twice as long and twice as rude.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "-M", "intelligence": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"rep": {"council": "+1"}},
        },
        {
            "label": "Enjoy the perks",
            "description": "Dogs get free treats at the bank.",
            "critical_success": "You win Best in Show at the county fair. You have a rosette, a trophy and a lot of explaining to do.",
            "success": "Free treats at the bank, pats in the street and a half-price bus fare. Life's good.",
            "mild_success": "The treats are nice, but they're mostly gravy bones.",
            "mild_failure": "A vet chases you down the high street with a thermometer. You don't want to know where it goes.",
            "failure": "You're taken to the dog warden's and spend the night in a kennel with a Labrador called Kevin. He snores.",
            "critical_failure": "A family adopts you from the kennels. They're very kind. It takes a week to explain.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Make the council walk you",
            "description": "It's the law. Read the letter.",
            "critical_success": "A council officer walks you every day for a month. You become best friends and he tells you there's a job free in the planning office.",
            "success": "A grumpy man from the council arrives with a lead. You go for a lovely walk around the park.",
            "mild_success": "He walks you, but only round the block, and he won't throw the ball.",
            "mild_failure": "He's very good at it. Too good. Neighbours start calling him your owner.",
            "failure": "He takes you to the vet for the booster jabs. You get them. Your arm hurts for days.",
            "critical_failure": "The council sends a whole team, a van and a muzzle. You're the lead story in the local paper.",
            "critical_success_sets": {"flags": ["best_friend"]},
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "critical_success": "A council officer walks you every day for a month. You get on very well, though {friend} is still your best friend, and he tells you there's a job free in the planning office.",
                }
            ],
            "checks": {"social": 1, "fitness": 1},
            "effects": {"fitness": "+M", "happiness": "+M"},
            "failure_effects": {"health": "-S"},
        },
        {
            "label": "Ignore the letter",
            "description": "Paperwork goes away if you don't look at it.",
            "critical_success": "The council finds a dog registered as you, and fixes both records. It's a beautiful moment for you and the dog.",
            "success": "Nobody ever follows it up. You keep the tag on your keys as a lucky charm.",
            "mild_success": "Nothing happens, apart from the odd postman throwing you a biscuit.",
            "mild_failure": "A reminder arrives about your flea treatment. Then another. They're getting firmer.",
            "failure": "The council fines you for being an unwalked dog. The fine is addressed to your owner, who is also you.",
            "critical_failure": "You come home to find a large kennel built on your bed. It has your name on it.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "money_lost": {"failure": "-S"},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Just renew it",
            "description": "There's a discount, and you have the fur for it.",
            "critical_failure": "They book you in for the vet.",
            "failure": "The discount is for small breeds only.",
            "mild_failure": "You get a tag that jingles all day.",
            "mild_success": "Renewed, with a small saving.",
            "success": "Half price, free biscuits and the run of the park.",
            "critical_success": "Best in Show. There's prize money.",
            "conditions": {
                "form": "werewolf",
            },
            "difficulty": "easy",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "money": "+S",
            },
            "failure_effects": {
                "stress": 15,
            },
        },
    ],
}
