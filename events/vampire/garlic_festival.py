# The Garlic Festival

EVENT = {
    "id": "vamp_garlic_festival",
    "forms": ["vampire"],
    "weight": 1.5,
    "weight_grows": 0.5,
    "no_tokens": True,
    "title": "The Garlic Festival",
    "description": (
        "The town has announced its first ever Garlic Festival. Suspiciously, "
        "it's being held right outside your house. There's a garlic bread "
        "eating contest, a garlic queen and a man selling garlic ice "
        "cream.\n\n"
        "The organiser keeps looking at your windows and checking a "
        "photograph."
    ),
    "options": [
        {
            "label": "Hold your breath and attend",
            "description": "Act natural. Don't breathe.",
            "critical_success": "You go the whole festival without a breath, win the raffle and the garlic bread contest by forfeit, and the organiser tears up the photograph.",
            "success": "You make it through the whole festival without breathing once. Being undead has its perks. You even win a raffle.",
            "mild_success": "You hold your breath all day and nobody suspects, but you turn a startling shade of blue and three people try to give you first aid.",
            "mild_failure": "You gasp once near the garlic ice cream. Your face swells like a pumpkin, but you blame an allergy to fun and leave early.",
            "failure": "You breathe in at the garlic bread stall and come out in hives the size of saucers. People notice.",
            "critical_failure": "You breathe in just as the Garlic Queen's sceptre waves past your nose. You collapse in a smoking heap and spend a month in your coffin with ice packs.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"health": "-S", "social": "+M", "happiness": "+M"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Inhaled the Garlic Festival's prize-winning garlic bread and simply crumbled",
        },
        {
            "label": "Sabotage it with onions",
            "conduct": "shifty",
            "description": "Swap every garlic bulb for a shallot.",
            "critical_success": "The swap is flawless. The festival flops so hard the organiser moves away, and the town holds an annual Onion Day without ever knowing why.",
            "success": "Nobody can tell the difference. The festival is a flop and is quietly renamed 'Onion Day'.",
            "mild_success": "Most bulbs get swapped, but you handle so much garlic doing it that your hands blister for a week. The festival is noticeably less garlicky.",
            "mild_failure": "You swap half the bulbs before your fingers start to smoke. The festival goes ahead, slightly oniony, and you spend the weekend in oven gloves.",
            "failure": "You're caught carrying four sacks of shallots at 3am. The organiser takes your photo. It doesn't come out.",
            "critical_failure": "You mix up the sacks in the dark and personally carry in four extra sacks of garlic. The festival is a record success. Your arms are not.",
            "text_variants": [
                {
                    "conditions": {"flags": ["elected_councillor"]},
                    "success": "You use your powers as a councillor to declare it Onion Day. The minutes are very short and nobody can tell the difference.",
                    "failure": "You're caught with four sacks of shallots. 'COUNCILLOR IN ONION SCANDAL' runs for a fortnight.",
                }
            ],
            "checks": {"intelligence": 1},
            "effects": {"health": "-S", "stress": "-M", "happiness": "+S"},
            "failure_effects": {"health": "-L", "stress": "+M"},
        },
        {
            "label": "Hide in your coffin all weekend",
            "description": "Lid down, earplugs in.",
            "critical_success": "You sleep so deeply you wake refreshed, the street smells of nothing and someone has left a cake with a note thanking you for your 'lovely quiet house'.",
            "success": "You sleep through the whole thing. When you emerge, the festival has gone and someone has left you a garlic-free cake.",
            "mild_success": "You sleep through most of it, but the parade passes right by your window and you dream about bread all weekend.",
            "mild_failure": "A brass band sets up on your doorstep. You don't sleep a wink, and the lid smells faintly of garlic butter for weeks.",
            "failure": "Somebody pushes leaflets through the air holes of your coffin. Garlic-scented leaflets.",
            "critical_failure": "The organisers use your coffin as a table for the garlic bread contest. All weekend. You can't get out without being seen.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"health": "-S", "stress": "-S"},
            "failure_effects": {"health": "-M"},
        },
        {
            "label": "Become the Garlic Queen",
            "description": "Hide in plain sight. Wear the crown.",
            "critical_success": "You win the crown in a landslide, give a speech so moving the organiser burns the photograph, and have the crown remade in gold.",
            "success": "In a stunning twist, you win the crown, give a gracious speech and nobody ever suspects a thing.",
            "mild_success": "You win, but the sash is lined with garlic. You smile through the photos while your neck slowly blisters.",
            "mild_failure": "You come runner-up, which only involves a small garlic brooch. You wear it for four seconds before your lapel starts smouldering.",
            "failure": "The crown is made of garlic. Of course it is.",
            "critical_failure": "You win, and the crowd celebrates by throwing garlic bread. You survive by hiding under the stage until midnight, smoking gently.",
            "checks": {"social": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"health": "-S", "social": "+L", "happiness": "+L"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Crowned Garlic Queen, then dissolved on stage during the acceptance speech",
        },
        {
            "label": "Send {hench} with a clipboard",
            "description": "Official. Very official.",
            "conditions": {"flags": ["has_henchperson"]},
            "critical_success": "{hench} returns having moved the whole festival to the next county, with the organiser's written thanks.",
            "success": "{hench} shuts it down on a health and safety matter they made up in the car.",
            "mild_success": "{hench} gets it moved three doors along.",
            "mild_failure": "{hench} comes back with a free garlic loaf and breathes on you.",
            "failure": "{hench} enters the eating contest and forgets why they went.",
            "critical_failure": "{hench} is crowned Garlic Queen and parades past your window all afternoon.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"health": "-S", "stress": "+S"},
        },
    ],
}
