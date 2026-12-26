# The Chocolate Box Without a Map

EVENT = {
    "id": "season_valentines_chocolate_box",
    "season": "valentines",
    "weight": 2,
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Chocolate Box Without a Map",
    "description": (
        "Somebody has given you a heart-shaped box of chocolates. The little leaflet that says which one is which has gone missing. There are twenty-four chocolates, all brown, all smug.\n\n"
        "Last year you bit into a coffee one and made a noise the neighbours still mention."
    ),
    "options": [
        {
            "label": "Bite one and hope",
            "description": "Romance is a gamble.",
            "critical_success": "Every single one you try is a perfect salted caramel. You start to suspect the box likes you.",
            "success": "You get a hazelnut, a caramel and a strawberry cream in a row. It is the best luck you have had all year.",
            "mild_success": "Mostly nice ones, with one fudge that tastes of regret. You can live with that.",
            "mild_failure": "You hit a violet cream. It tastes of a bathroom. You eat another to fix it, and it is also violet.",
            "failure": "Coffee again. The noise is made. A neighbour knocks to ask if everything is all right.",
            "critical_failure": "It is coffee, then marzipan, then coffee in marzipan. You lie on the floor for a while and think about your choices.",
            "checks": {"health": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
        },
        {
            "label": "Squeeze each one for clues",
            "description": "Science, essentially.",
            "critical_success": "You work out the whole box from pressure alone. You label it in felt-tip and your friends call you the Chocolate Oracle.",
            "success": "Your squeezing is oddly accurate. You avoid every coffee one and feel like a genius with sticky thumbs.",
            "mild_success": "You dodge the worst of them, though you do leave twelve chocolates with dents in.",
            "mild_failure": "The squeezing tells you nothing, and you have now touched all of them. Nobody else will want the rest.",
            "failure": "You flatten six chocolates into a brown paste. The box looks like it has been in an accident.",
            "critical_failure": "A caramel one bursts across your good shirt. It is the colour of a crime scene and just as hard to get out.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "money_lost": {"critical_failure": "-XS"},
        },
        {
            "label": "Share the box and make it a game",
            "description": "Let someone else find the coffee one.",
            "critical_success": "Everybody brings a chocolate they have never tried and the room is in stitches. Someone starts a spreadsheet of the results.",
            "success": "You make people guess flavours blindfolded. The shrieks are tremendous, and you do not get the coffee one.",
            "mild_success": "A few people play along. The coffee one goes to the person who deserved it.",
            "mild_failure": "Everybody nibbles the edges and puts them back. The box is now half full of half chocolates.",
            "failure": "You get all the coffee ones. Everybody else gets the nice ones. They apologise while eating them.",
            "critical_failure": "Somebody takes the last strawberry cream and you find out they were not supposed to. There is a short, loud argument about hearts.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "text_variants": [
                {
                    "conditions": {"partner": ["dating", "married"]},
                    "success": "{partner} wears the blindfold. They get the coffee one, you get the kiss. A very good evening.",
                    "failure": "{partner} has eaten all the nice ones while you were blindfolded.",
                }
            ],
        },
        {
            "label": "Leave the box shut",
            "description": "Put it in a cupboard and call it art.",
            "critical_success": "You forget about it until next spring, find it, and every chocolate is somehow perfect. You have never felt so wise.",
            "success": "You decide it is a decoration. It looks lovely on the shelf and nobody ever has to be disappointed.",
            "mild_success": "A calm, sensible evening. You can still hear the box.",
            "mild_failure": "You can't stop thinking about it. At two in the morning you stand in the kitchen with a spoon and a plan.",
            "failure": "The box sits there for a week, judging you. You eat the whole thing in one go to make it stop.",
            "critical_failure": "You hide it so well you lose it. The box turns up in June, and so does a smell.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
    ],
}
