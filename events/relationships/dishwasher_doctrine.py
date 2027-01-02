# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_rel_dishwasher_doctrine [relationships/after_rel_dishwasher_doctrine.py]: buy_a_second_tiny_dishwasher on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Dishwasher Doctrine

EVENT = {
    "id": "rel_dishwasher_doctrine",
    "stages": ["young_adult", "adult", "senior"],
    "conditions": {"partner": ["dating", "married"]},
    "title": "The Dishwasher Rules",
    "description": (
        "You loaded the dishwasher this morning. When you open it tonight, every plate has been taken out and put back in, in a completely different order. Mugs now face downwards. The cutlery has been sorted by size.\n\n"
        "{partner} is standing behind you, holding a tea towel, looking calm in a way that means they have been waiting for this."
    ),
    "options": [
        {
            "label": "Demand to see the rules",
            "key": "demand_to_see_the_doctrine",
            "description": "There must be rules. Write them down.",
            "critical_success": "{partner} produces a laminated diagram. You both laugh until you cry, and the diagram goes on the fridge with a heart drawn on it.",
            "success": "The rules turn out to be oddly sensible. You agree a treaty, and the plates have never been cleaner.",
            "mild_success": "You get a rough list of rules. You will forget most of them, but it was nice to be asked.",
            "mild_failure": "The rules are 'obvious', and also change depending on the day. You nod through twenty minutes of it.",
            "failure": "There are rules about the rules. You leave the kitchen with a headache and a strong feeling you are on probation.",
            "critical_failure": "{partner} has a ten-year-old notebook of dishwasher grievances and starts reading from page one.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "rel_thermostat_war", "outcome": "win", "within_days": 20}
                        ]
                    },
                    "success": "The rules turn out to be part of the peace agreement from the Great Thermostat War. You follow them, and the plates have never been cleaner.",
                    "failure": "There are rules about the rules, and rule four restarts the fight about the thermostat. You leave the kitchen very cold.",
                    "mild_failure": "You agree a peace deal. It's shorter than the thermostat one, but only just.",
                }
            ],
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "stress": "-XS"},
        },
        {
            "label": "Reload it wrongly on purpose",
            "description": "If it's a war, you'll be thorough.",
            "critical_success": "You build a leaning tower of plates so absurd that {partner} snorts with laughter and puts down the tea towel for good.",
            "success": "The plates are so wrong that {partner} gives up and just starts laughing. The dishwasher is yours from now on.",
            "mild_success": "It's a draw. {partner} sighs, rolls their eyes and leaves the bowls where you put them.",
            "mild_failure": "Nothing gets properly clean, and you eat off a damp plate tomorrow while {partner} watches.",
            "failure": "A glass breaks in the machine. {partner} says nothing, which is much worse than saying something.",
            "critical_failure": "You flood the kitchen. {partner} says nothing, mops it up in total silence and sleeps with the door shut.",
            "checks": {"happiness": 1, "stress": -1},
            "money_lost": {"critical_failure": "-S", "failure": "-XS"},
            "effects": {"happiness": "+M", "stress": "+XS"},
        },
        {
            "label": "Hand over the dishwasher for good",
            "description": "Peace costs very little. It's only plates.",
            "critical_success": "{partner} is so touched by the surrender that they take over all your chores for the week and bring you a biscuit.",
            "success": "{partner} is delighted and sweetly grateful. The kitchen has never looked better, and you have never felt so free.",
            "mild_success": "{partner} accepts your surrender with a small, tight, victorious nod. It is fine.",
            "mild_failure": "You hand it over, but now you're expected to tell {partner} every time you use a fork.",
            "failure": "{partner} takes it as an admission of guilt on other matters too, and brings up the thing about the bins.",
            "critical_failure": "The next day you find a rota. It has your name on it, three times a week, in {partner}'s neatest handwriting.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Buy a second, tiny dishwasher",
            "description": "One each. Separate machines, separate peace.",
            "critical_success": "The tiny dishwasher is the cutest thing either of you has ever seen. You both fight over who gets to use it, and it is lovely.",
            "success": "It works beautifully, fits one plate and a spoon, and ends the war. You have a story for every dinner party.",
            "mild_success": "It cleans a mug at a time. It ends the war, though you now have a tiny dishwasher to explain.",
            "mild_failure": "It cleans nothing, but it does make a very satisfying noise. {partner} borrows it anyway.",
            "failure": "It leaks, there's a puddle under the cupboard, and neither of you will admit whose idea it was.",
            "critical_failure": "It arrives with the wrong plug, a missing hose and no instructions. {partner} reads the 'return policy' aloud, slowly.",
            "checks": {"money": 1, "social": 1},
            "effects": {"money": "-S", "happiness": "+M"},
        },
    ],
}
