# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   pigeon_appeal [sports_and_competitions/pigeon_appeal.py]: accept_the_bribe on a win (in 2 to 6 days)
#   pigeon_returns [sports_and_competitions/pigeon_returns.py]: interrogate_sir_flapsworth on a win (in 6 to 14 days)
# --- End of story links ---

# The Pigeon-Racing Scandal

EVENT = {
    "id": "sport_pigeon_scandal",
    # Drawn often: several stories branch from it.
    "weight": 10,
    "title": "The Pigeon-Racing Scandal",
    "description": (
        "There is a big scandal at the Mid-Snoddington Pigeon Racing Cup: last year's champion, a pigeon called Sir Flapsworth, has been seen taking the bus.\n\nAs the only person in town without a racing pigeon, you have been appointed Chief Investigator. You have a magnifying glass and a hat that says 'INSPECTOR'."
    ),
    "options": [
        {
            "label": "Interrogate Sir Flapsworth",
            "description": "Bright lamp, hard chair, tiny cup of seeds.",
            "critical_success": "Sir Flapsworth confesses in minutes and names every other pigeon that rides the bus. The Pigeon Racing Board gives you a medal and your own tiny lamp.",
            "success": "After six hours he gives in and coos a full confession. The Pigeon Racing Board awards you a medal shaped like a crumb.",
            "mild_success": "Sir Flapsworth admits to taking the bus, but only 'on rainy days'. The Board accepts a partial confession and awards you half a crumb.",
            "mild_failure": "Sir Flapsworth says nothing, but leaves behind a feather that might be a clue. It isn't. You keep it anyway.",
            "failure": "Sir Flapsworth stares at you in silence for six hours, then pecks your magnifying glass and walks out. You somehow feel like the guilty one.",
            "critical_failure": "Sir Flapsworth turns the lamp round and interrogates YOU. Within the hour you've confessed to every bus fare you ever skipped.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"intelligence": "+M", "social": "+M"},
        },
        {
            "label": "Go undercover as a pigeon",
            "description": "Grey jumper, bobbing head, total commitment.",
            "critical_success": "The flock trusts you so completely they make you their leader. You catch the gang making fake bus passes and are carried home by forty pigeons.",
            "success": "The flock accepts you as one of their own. You discover a big gang making fake bus passes and become a local legend.",
            "mild_success": "You solve the case, but now you can't stop bobbing your head when you walk. People have noticed.",
            "mild_failure": "The flock gets suspicious when you won't eat seeds off the pavement. You leave with half a clue and a seed stuck in your teeth.",
            "failure": "You act so much like a pigeon that you are entered in the next race. You come last. You are disqualified for 'not flying'. Also for 'being a person'.",
            "critical_failure": "You're mistaken for a real pigeon and shipped to a racing loft in the next county. Two days later you're released at a race start and have to walk home.",
            "checks": {"social": 1, "health": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "rebel_shed_tattoo",
                                "option": "get_the_pigeon",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "The pigeon tattoo tells them you can be trusted. The flock accepts you at once and you discover a big gang making fake bus passes.",
                    "mild_success": "Your tattoo does most of the talking. You learn something, though it's mainly about crumbs.",
                    "failure": "Your tattoo turns against you and enters you in the next race. You come last.",
                }
            ],
        },
        {
            "label": "Ride the bus yourself",
            "description": "Follow the evidence. Route 42.",
            "critical_success": "You catch Sir Flapsworth in the act, with a bus pass and a fake moustache. The bus company gives you a lifetime pass and the driver salutes.",
            "success": "You find all the racing pigeons on the top deck, reading newspapers. You solve the case and get a free day pass.",
            "mild_success": "You spot Sir Flapsworth getting off at the racecourse, but miss the stop yourself. Solid evidence, but a long walk back.",
            "mild_failure": "You ride the wrong route for six hours and see one pigeon, which turns out to be a paper bag. Lovely countryside, though.",
            "failure": "You fall asleep and wake up at the end of the line in a town where pigeons are the government. They have heard about you.",
            "critical_failure": "You fall asleep, are mistaken for lost property and spend the night locked in the depot. At dawn the pigeons ride past and wave.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "stress": "-M"},
        },
        {
            "label": "Accept the bribe",
            "description": "The pigeon owners offer you a bag of 'treats'.",
            "critical_success": "The bag is crammed with far more gold coins than any pigeon is worth, and a signed photo of Sir Flapsworth. You clear the pigeon and go home rich.",
            "success": "The treats are actually a bag of gold coins. You declare Sir Flapsworth innocent and buy yourself a very nice hat. It has no feathers in it. You checked.",
            "mild_success": "The bag holds a few coins and a lot of seeds. You declare Sir Flapsworth innocent and spend a week picking seeds out of your pockets.",
            "mild_failure": "The bag holds one coin and a note saying 'more to follow'. Nothing follows. Except, eventually, quite a lot of pigeons.",
            "failure": "The treats are actually a bag of birdseed. Every pigeon in the county now follows you everywhere, cooing accusingly.",
            "critical_failure": "The bribe was a trap set by the Pigeon Racing Board. They take away your INSPECTOR hat and the whole committee pecks you in public.",
            "checks": {"money": 1, "social": 1},
            "critical_success_effects": {"money": 500},
            "effects": {"money": "+S", "stress": "-S"},
            "critical_failure_effects": {"social": -35},
        },
    ],
}
