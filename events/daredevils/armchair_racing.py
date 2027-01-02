# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_dare_armchair_racing [daredevils/after_dare_armchair_racing.py]: work_in_the_pit_crew on a loss (in 2 to 8 days)
#   after_dare_armchair_racing_well [daredevils/after_dare_armchair_racing_well.py]: work_in_the_pit_crew on a win (in 2 to 8 days)
# --- End of story links ---

# Racing motorised armchairs on the ring road at midnight.

EVENT = {
    "id": "dare_armchair_racing",
    "title": "Armchair Racing",
    "description": (
        "There's a secret racing scene in town, and it's all armchairs. People have bolted lawnmower engines under old armchairs and they race them round the ring road at midnight. {name}, you've been offered a seat in a big floral armchair called 'The Duchess'.\n\nThe Duchess has no brakes, but she does have a footrest that goes up."
    ),
    "stages": ["teen", "young_adult"],
    "options": [
        {
            "label": "Race The Duchess flat out",
            "description": "Lean back to go faster.",
            "critical_success": "You win by a cushion's length. The Duchess is retired in your honour and put in a glass case.",
            "success": "You take second place in a photo finish. Not bad for your first race.",
            "mild_success": "You finish. Last, but you finish, with all the stuffing still in.",
            "mild_failure": "The Duchess flips at the roundabout. You land on a pouffe, luckily.",
            "failure": "The Duchess flips at the roundabout and there's nothing soft to land on.",
            "critical_failure": "The footrest goes up at top speed.",
            "text_variants": [
                {
                    "conditions": {"experiences": ["driving"]},
                    "success": "You take the roundabout carefully, checking your mirror and signalling, in a floral armchair. Second place in a photo finish.",
                    "mild_failure": "You stop to indicate. Armchairs stream past.",
                    "failure": "Your driving test never covered armchairs. The Duchess flips at the roundabout and there's nothing soft to land on.",
                },
            ],
            "checks": {"fitness": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L"},
            "failure_effects": {"health": -30},
            "deadly": "Crashed a racing armchair on the ring road at midnight",
            "sets": {"personality": {"daring": "+1"}},
        },
        {
            "label": "Drive steady and cautious",
            "description": "You can't win if you don't finish.",
            "critical_success": "Everyone else crashes. You roll slowly over the line and win. The crowd goes wild.",
            "success": "A tidy race and a solid finish. Racers nod at you. You're one of them now.",
            "mild_success": "You finish slowly. A pensioner on a mobility scooter overtakes you.",
            "mild_failure": "A rival armchair rams you into the kerb.",
            "failure": "A rival armchair rams you into the kerb, and then into the underpass.",
            "critical_failure": "You're hit by a sofa. A three-seater.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"health": -25},
            "deadly": "Rammed by a three-seater sofa in a midnight race",
        },
        {
            "label": "Work in the pit crew",
            "description": "Plump the cushions. Top up the oil.",
            "critical_success": "Your cushion-plumping is so fast your team wins. You're asked to run the pit crew permanently.",
            "success": "You do a great job in the pits. You're invited back every Friday.",
            "mild_success": "You help a bit. Mostly by holding a torch.",
            "mild_failure": "You put the cushion in back to front. The driver is furious.",
            "failure": "You spill the petrol on the little lace mat.",
            "critical_failure": "The police arrive and you're the only one who didn't run.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
        {
            "label": "Go home to your own armchair",
            "description": "It doesn't go anywhere. That's the point.",
            "critical_success": "You have the best night's sleep of your life in your own armchair. Bliss.",
            "success": "A quiet night in. You hear engines far away and feel pleased with yourself.",
            "mild_success": "A quiet night. You check the racing results on your phone anyway.",
            "mild_failure": "Your mates say you've become boring. You might have.",
            "failure": "Your armchair breaks as you sit in it. Even it wanted to go racing.",
            "critical_failure": "Your armchair has been stolen. You see it on the ring road the following week.",
            "money_lost": {"critical_failure": "-S", "failure": "-S"},
            "effects": {"stress": "-M"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
