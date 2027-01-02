# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   election_scandal [election/scandal.py]: any option (next day)
# May book:
#   election_first_surgery [election/first_surgery.py]: any option except concede_to_the_goat_early on a win (in 4 to 9 days), if its conditions hold
#   election_goat_deputy [election/bramble_wants_a_deputy.py]: any option except concede_to_the_goat_early on a loss (in 4 to 10 days); concede_to_the_goat_early on extreme failure or high failure or mild failure or mild success or high success (in 4 to 10 days), if its conditions hold
# --- End of story links ---

# Running for the Council, the end (after election_scandal): polling day
# and the count. Winning sets elected_councillor, a small allowance and
# council standing; losing ends the chain. Every election_ flag but the
# win is cleared here.

EVENT = {
    "id": "election_polling_day",
    "title": "Polling Day",
    "description": (
        "Polling day. The polling station is the scout hut, and there is a queue, which "
        "has never happened before. The goat is standing outside, which is almost "
        "certainly against the rules.\n\n"
        "By ten at night the votes are piled up in the village hall and the count "
        "begins. The returning officer has a clipboard, a torch and a look of great "
        "seriousness. It's close."
    ),
    "followup_only": True,
    "sets": {
        "flags": [
            "-election_candidate",
            "-election_slogan",
            "-election_endorsed",
            "-election_scandal",
        ]
    },
    "options": [
        {
            "label": "Wait for the count with dignity",
            "description": "Sit still. Look calm. Do not chew your nails on camera.",
            "critical_success": "A landslide! You win by four hundred votes. The goat bows its head, takes off its sash with its teeth and hands it to you. You are Councillor {name}.",
            "success": "You win! By sixty-two votes. The goat's supporters weep. You are now a councillor, with a small wage and a name badge.",
            "mild_success": "You win by three votes, after two recounts and a vote found in the goat. Councillor {name}. It counts.",
            "mild_failure": "You lose by three votes. You shake the goat's hoof. It's a classy moment. Mostly.",
            "failure": "The goat wins again. You clap politely, go home and stare at the wall for a while.",
            "critical_failure": "You come third, behind the goat and a vote someone wrote in for 'a different goat'. You keep your dignity. Just about.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"happiness": "-M", "stress": "+M"},
            "sets": {"flags": ["elected_councillor"], "income": "+3", "rep": {"council": "+2"}},
        },
        {
            "label": "Rally the crowd with your slogan",
            "description": "One last chant outside the count. They know the words.",
            "conditions": {"flags": ["election_slogan"]},
            "critical_success": "The whole street chants your slogan as the result is read. You win in a landslide and the goat joins in the chant. Councillor {name}!",
            "success": "The slogan rings round the hall and the votes follow it. You win! Councillor {name}, with a name badge and a small wage.",
            "mild_success": "A half-hearted chant, a narrow win. You're a councillor. Nobody's chanting now, but you are.",
            "mild_failure": "The chant fades out halfway through. So does your lead. You lose, narrowly, and shake the goat's hoof.",
            "failure": "The goat's crowd chants louder, and the goat wins. Your slogan will look good on a mug, at least.",
            "critical_failure": "Your crowd chants the goat's name by mistake, and so does the count. You lose badly.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"happiness": "-M", "stress": "+M"},
            "sets": {"flags": ["elected_councillor"], "income": "+3", "rep": {"council": "+2"}},
        },
        {
            "label": "Trust your good name",
            "key": "ride_your_good_name",
            "description": "Respected backers, no scandal. Let the votes come in.",
            "conditions": {"flags": ["election_endorsed", "-election_scandal"]},
            "critical_success": "Every vote goes your way but one, and that one's from the goat. Councillor {name}, by a mile.",
            "success": "Your good name and loyal backers win it for you. You win! Councillor {name}.",
            "mild_success": "Your good name is only just enough. A narrow win, but a win. Councillor {name}.",
            "mild_failure": "Your good name wasn't quite enough. You lose by very little, with your head held high.",
            "failure": "It turns out everybody likes you and still voted for the goat. Habit. You lose.",
            "critical_failure": "Your backers forget to vote. All of them. They went to the wrong scout hut. You lose.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"happiness": "-M", "stress": "+M"},
            "sets": {"flags": ["elected_councillor"], "income": "+3", "rep": {"council": "+2"}},
        },
        {
            "label": "Throw a victory parade before the count",
            "description": "Be brave. Bring a parade float.",
            "critical_success": "Your parade float, a giant papier-mâché head of you, rolls up just as you win by a landslide. Councillor {name}, already celebrating.",
            "success": "The parade is a brave idea, and it works: you win! The brass band was already booked anyway.",
            "mild_success": "You win by two votes, which is lucky, because the float cost a fortune and the band won't leave.",
            "mild_failure": "You lose by two votes, with a brass band playing your victory song. You stand there until they stop. They don't stop.",
            "failure": "You lose. The float, a giant head of you, has to be pushed back home through town as everyone watches. You have a small meltdown in the car park.",
            "critical_failure": "You lose. The giant head of you catches fire in the car park. You scream at the goat. The goat stares back. You have a complete meltdown on local telly.",
            "checks": {"social": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"happiness": "-M", "stress": 25},
            "sets": {"flags": ["elected_councillor"], "income": "+3", "rep": {"council": "+2"}},
            "deadly": "Run over by a parade float shaped like their own face",
            "money_lost": {"mild_success": "-M"},
        },
        {
            "label": "Concede to the goat early",
            "description": "Go out gracefully, before anybody counts anything.",
            "critical_success": "Your concession speech is so gracious the goat makes you its deputy. It's unpaid and the goat eats the paperwork, but the council likes you.",
            "success": "You concede with real class. The goat wins, and the council remembers your good manners.",
            "mild_success": "You concede, a bit tearfully. People say it was very dignified. The goat burps.",
            "mild_failure": "You concede before learning you were winning. The goat wins by default. Oops.",
            "failure": "You concede, and then the count shows you'd have won by forty. Nobody can undo it now.",
            "critical_failure": "You concede, you'd have won by a landslide, and the goat is filmed laughing. Goats can't laugh. This one does.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"happiness": "-M"},
            "sets": {"rep": {"council": "+1"}},
        },
        {
            "label": "Call in the dead vote",
            "description": "You were declared dead once. You know some dead people.",
            "critical_failure": "The returning officer remembers that you're dead too and strikes you off.",
            "failure": "The dead turn up and vote for the goat.",
            "mild_failure": "They're slow walkers and miss the deadline.",
            "mild_success": "A few ice-cold votes arrive. It isn't quite enough.",
            "success": "A surprising late surge. You win.",
            "critical_success": "A huge win, thanks to the dead. Every one of them is very proud of you.",
            "conditions": {
                "experiences": ["declared_dead"],
            },
            "difficulty": "hard",
            "checks": {
                "social": 1,
            },
            "sets": {
                "flags": ["elected_councillor"],
                "income": "+3",
                "rep": {
                    "council": "+2",
                },
            },
            "effects": {
                "happiness": "+L",
                "social": "+M",
            },
            "failure_effects": {
                "happiness": -20,
                "stress": 20,
            },
        },
    ],
}
