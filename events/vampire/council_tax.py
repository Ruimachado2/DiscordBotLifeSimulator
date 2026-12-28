# Four Hundred Years of Council Tax
# The council assumes a vampire must have lived here for centuries.

EVENT = {
    "id": "vamp_council_tax",
    "forms": ["vampire"],
    "title": "Four Hundred Years of Council Tax",
    "description": (
        "A very thick letter arrives from the council. They've been "
        "updating their records, found the word 'vampire' next to your name "
        "and assumed you've been at this address since the year 1612.\n\n"
        "They would like four hundred years of council tax. With "
        "interest. By Friday."
    ),
    "options": [
        {
            "label": "Argue that you're a different person",
            "text_variants": [
                {
                    "conditions": {"flags": ["elected_councillor"]},
                    "success": "'Councillor,' says the officer, standing up. Your 'ancestor' is found to owe the lot, and he's long dead.",
                    "failure": "'Councillor,' says the officer, 'your signature on last week's minutes matches the one from 1612. Exactly.'",
                },
            ],
            "description": "That was somebody's great-great-great-great... grandad.",
            "critical_success": "You produce a wonderful fake family tree with portraits. The council apologises and sends you a commemorative mug.",
            "success": "They believe you. Your 'ancestor' owes the money, and he's long dead.",
            "mild_success": "They halve the bill, but they want a photo of your grandad. You don't show up in photos.",
            "mild_failure": "Your family tree has the same name on every branch. They ask some questions.",
            "failure": "Your signature on the form matches the one from 1612. Exactly.",
            "critical_failure": "The council sends an inspector, who turns out to be a hunter with a clipboard. You pay just to get rid of him.",
            "checks": {"intelligence": 1, "social": 1},
            "money_lost": {"mild_success": "-S"},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"money": "-M", "stress": "+M"},
        },
        {
            "label": "Pay it in old coins from the cellar",
            "description": "Vampires get sent chests of the stuff. It's a welcome gift.",
            "critical_success": "The coins are so rare that the council's museum buys them. The council ends up owing you.",
            "success": "The council accepts a sack of gold sovereigns. Paid in full. Everyone's happy.",
            "mild_success": "They accept the coins, but only at face value. You overpay by quite a lot.",
            "mild_failure": "Half the coins are from countries that don't exist any more. They want the rest in pounds.",
            "failure": "The coins are confiscated as 'historical treasure'. You still owe the council tax.",
            "critical_failure": "A museum declares your whole cellar a heritage site. There are school trips through your house now.",
            "checks": {"intelligence": 1},
            "effects": {"money": "-M", "stress": "-L"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "money_gained": {"critical_success": "+M"},
            "standing": {"success": {"council": "+1"}},
        },
        {
            "label": "Hypnotise the council officer",
            "description": "Look into my eyes. You see no debt.",
            "critical_success": "The officer clears your debt, writes 'charming' on your file and goes home humming. You get a refund for 1847.",
            "success": "The officer agrees you owe nothing. He leaves in a daze, whistling.",
            "mild_success": "He clears half the bill before blinking. Then he asks for a biscuit.",
            "mild_failure": "He's wearing sunglasses. Indoors. In winter. It doesn't work.",
            "failure": "He's immune. He's from the council. Nothing gets through to them.",
            "critical_failure": "You hypnotise yourself in the reflection of his glasses. You pay the bill twice and sign up for the council newsletter.",
            "checks": {"social": 1},
            "difficulty": "hard",
            "effects": {"money": "+M", "stress": "-M"},
            "failure_effects": {"money": "-L", "stress": "+M"},
        },
        {
            "label": "Ignore the letter",
            "description": "They've waited four hundred years. What's another few?",
            "critical_success": "The council's computer crashes and takes your file with it. The silence is lovely.",
            "success": "No more letters arrive. Maybe they forgot. Councils do.",
            "mild_success": "They send a reminder, then another, then they seem to lose interest.",
            "mild_failure": "The letters keep coming. They're red now. Then black. Then on fire.",
            "failure": "Bailiffs arrive and take your favourite candelabra.",
            "critical_failure": "Bailiffs arrive at noon and open the curtains to 'value the room'. You spend the day in the airing cupboard.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"money": "-M", "health": "-S"},
        },
        {
            "label": "Show them your death certificate",
            "description": "You've been declared dead before. It's still in the drawer.",
            "conditions": {"experiences": ["declared_dead"]},
            "critical_success": "The council apologises for troubling the deceased, cancels the debt and sends a small refund from 1698.",
            "success": "A dead person owes nothing. The officer stamps the file and wishes you a restful eternity.",
            "mild_success": "They cancel half. The other half was run up before you died.",
            "mild_failure": "The officer points out the certificate has been un-declared. She is very thorough.",
            "failure": "Waving it about only convinces them you really are that old.",
            "critical_failure": "They declare you officially alive since 1612 and add the interest.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+M", "money": "-S"},
        },
    ],
}
