# Best in Show

EVENT = {
    "id": "pet_best_in_show",
    "conditions": {"pets": {"min": 1}},
    "title": "Best in Show",
    "description": (
        "The village pet show is this weekend. The prize is a rosette, a "
        "year's supply of pet food and eternal bragging rights.\n\n"
        "Last year's winner, a poodle called Duchess, has won six years "
        "in a row. Her owner has been seen practising acceptance speeches "
        "in the café."
    ),
    "options": [
        {
            "label": "Train hard for weeks",
            "description": "Agility course in the back garden.",
            "critical_success": "{pet} does the course backwards, blindfolded, in record time. Duchess retires on the spot. You win the rosette, the food and a mention in the national press. The rosette goes on the wall for good.",
            "success": "{pet} clears every jump and bows at the end. Duchess's owner faints. You win.",
            "mild_success": "{pet} wins, but only after stopping mid-course to sniff a judge for a full minute. Victory is yours. The judge's dignity is not.",
            "mild_failure": "{pet} does a flawless round, then lies down on the finish line and refuses to cross it. You come second to Duchess by a whisker.",
            "failure": "{pet} does the course perfectly, then does it again, in reverse, eating the judges' sandwiches.",
            "critical_failure": "{pet} takes the course at full speed, clears the fence and the car park, and is found an hour later in the café eating Duchess's cake.",
            "checks": {"health": 1, "intelligence": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "money": "+S", "stress": "+S"},
            "critical_success_sets": {"flags": ["item_show_rosette"]},
        },
        {
            "label": "Fancy costume",
            "description": "A tiny tuxedo. A tiny top hat.",
            "critical_success": "{pet} struts out in the tuxedo and the whole crowd stands. A magazine wants a photoshoot and Duchess's owner asks who your tailor is.",
            "success": "{pet} wins 'Best Dressed' and the hearts of everyone in the village. The photo is on the parish newsletter.",
            "mild_success": "{pet} looks dashing for exactly ten seconds before shrugging off the tuxedo. The photo is still lovely, if a little blurry.",
            "mild_failure": "The top hat keeps sliding over {pet}'s eyes. {pet} spends the parade walking into things and gets a rosette for 'Effort'.",
            "failure": "{pet} eats the top hat. It squeaks again.",
            "critical_failure": "{pet} panics at the tuxedo, bolts through the judges' tent and wears it like a cape round the green. The vicar is knocked into the tombola.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"money": "-XS", "happiness": "+M", "social": "+M"},
        },
        {
            "label": "Spy on Duchess",
            "description": "Know your enemy.",
            "critical_success": "Your intel is perfect. Duchess is undone by bagpipes, a squirrel and a sudden urge to dig. {pet} wins, and Duchess's owner gives you a respectful nod.",
            "success": "You discover Duchess's secret: she hates bagpipes. A friend plays bagpipes during her round. You win by default.",
            "mild_success": "Your spying works and {pet} wins, but you were spotted leaving the hedge. Everyone in the café now whispers when you walk in.",
            "mild_failure": "You get stuck in the hedge for an hour and miss the whole round. You're not banned, but you've lost all credibility and most of your jumper.",
            "failure": "Duchess's owner catches you in the hedge. You are banned from the show, and the café, for the rest of the day.",
            "critical_failure_effects": {"social": -30},
            "critical_failure": "You fall out of the hedge onto the judges' table in the middle of Duchess's routine. You're banned from the show, the café and the bunting until Monday.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+M", "money": "+S"},
            "failure_effects": {"social": "-M", "happiness": "-S"},
        },
        {
            "label": "Just enjoy the day",
            "text_variants": [
                {
                    "conditions": {"flags": ["item_show_rosette"]},
                    "success": "You've already got a rosette at home. {pet} makes a dozen friends and you eat a lot of cake.",
                    "failure": "Duchess wins, and spends forty minutes mentioning your rosette.",
                }
            ],
            "description": "It's about the taking part.",
            "critical_success": "{pet} wins 'Friendliest Entrant', you win the raffle and the cake stall gives you leftovers for a week. The best day out in years.",
            "success": "You don't win, but {pet} makes a dozen friends and you eat a lot of cake. A lovely day.",
            "mild_success": "A pleasant day, although {pet} spends most of it asleep under a chair. You eat a lot of cake and nap a bit yourself.",
            "mild_failure": "It drizzles all afternoon and the cake runs out just before your turn. {pet} enjoys the mud, at least.",
            "failure": "Duchess wins again. Her owner's speech lasts forty minutes.",
            "critical_failure": "Duchess wins again and {pet} picks the podium moment to be sick on the rosette. Duchess's owner adds ten minutes to the speech to mention it.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+S"},
            "money_gained": {"critical_success": "+XS"},
        },
        {
            "label": "Enter Tripod",
            "description": "Three legs, all heart.",
            "conditions": {
                "happened": [{"event": "pet_rescue_centre", "option": "adopt_the_wobbly_dog"}]
            },
            "critical_success": "Tripod falls over twice, gets up twice and brings the whole tent to its feet. Best in Show, and Duchess's owner claps.",
            "success": "Tripod wins the judges, the crowd and a year's supply of food.",
            "mild_success": "Tripod takes a ribbon for Most Determined and eats it.",
            "mild_failure": "Tripod spots the postman in the crowd. The judging is abandoned.",
            "failure": "Tripod wees on the judging table with tremendous balance.",
            "critical_failure": "Tripod and Duchess elope through the cake tent. You are asked to leave.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
