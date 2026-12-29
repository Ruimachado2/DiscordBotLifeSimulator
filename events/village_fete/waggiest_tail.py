# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   fete_ferret_fan [village_fete/ferret_fan.py]: give_it_to_the_ferret on a win (in 3 to 8 days)
# --- End of story links ---

# The Waggiest Tail

EVENT = {
    "id": "fete_waggiest_tail",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Waggiest Tail",
    "description": "You're handed a clipboard and told to judge the Waggiest Tail. Nine dogs, nine owners and one ferret who has been entered under protest all await your eye.",
    "options": [
        {
            "label": "Give it to the ferret",
            "description": "Break new ground.",
            "critical_success": "The ferret wags for the first time in recorded history. Scientists are told. You're a visionary.",
            "success": "A bold choice. The crowd loves an underdog, even a long one.",
            "mild_success": "The ferret wins; three owners call it political.",
            "mild_failure": "The ferret doesn't wag. It hardly has anything you'd call a wag.",
            "failure": "The ferret bites the runner-up, who bites you.",
            "critical_failure": "All nine dogs chase the ferret through the cake tent with you attached to four leads.",
            "effects": {"happiness": "+M"},
            "checks": {"social": 1},
            "difficulty": "hard",
            "failure_effects": {"health": "-S", "stress": "+S"},
        },
        {
            "label": "Time the wags properly",
            "description": "Science will protect you.",
            "critical_success": "Your method is so rigorous that the losers applaud. The kennel club asks for your notes.",
            "success": "A clear winner at four wags a second. Nobody can argue with numbers.",
            "mild_success": "Your winner is fair, though you lost count round about the spaniel.",
            "mild_failure": "All the dogs stop wagging the moment you get your timer out.",
            "failure": "You drop the clipboard and a terrier eats the results.",
            "critical_failure": "You accidentally measure an owner. He's deeply wounded.",
            "effects": {"intelligence": "+S", "social": "+S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Declare a nine-way tie",
            "description": "You're not making enemies today.",
            "critical_success": "Owners weep and hug. A butcher donates sausages and a small fee for your diplomacy.",
            "success": "Everybody goes home with a ribbon and a waggy dog.",
            "mild_success": "Most are happy. The ferret's owner wanted it recorded as a ten-way tie.",
            "mild_failure": "The owners call you spineless, in front of the dogs.",
            "failure": "There's only one rosette, and you have to cut it up with nail scissors.",
            "critical_failure": "The owners unite against you. It's the first time they've agreed on anything.",
            "effects": {"stress": "-S", "social": "+S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
            "failure_sets": {"rep": {"neighbours": "-1"}},
            "text_variants": [
                {
                    "conditions": {"flags": ["elected_councillor"]},
                    "success": "It's the most councillor thing you've ever done. Everybody goes home with a ribbon and a waggy dog.",
                    "failure": "The owners demand to know whether this is council policy. It's in the local paper by teatime.",
                }
            ],
        },
        {
            "label": "Enter {pet} at the last minute",
            "description": "Tail or no tail.",
            "conditions": {"pets": {"min": 1}},
            "critical_success": "{pet} wins by popular acclaim, and nobody dares mention that you're the judge.",
            "success": "{pet} gets a ribbon and looks unbearably pleased.",
            "mild_success": "{pet} gets 'most promising'.",
            "mild_failure": "{pet} sits down with its back to the crowd.",
            "failure": "{pet} takes against the ferret.",
            "critical_failure": "{pet} leads all nine dogs into the cake tent.",
            "effects": {"happiness": "+M"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Enter yourself, as a registered dog",
            "description": "You still have the tag.",
            "conditions": {
                "happened": [
                    {
                        "event": "admin_licensed_as_dog",
                        "option": "ignore_the_letter",
                        # On a natural 20 the council fixes the records.
                        "outcome": ["mild_success", "success"],
                    }
                ]
            },
            "critical_success": "Your paperwork is in order and your wag is superb. You take the rosette and the sausages.",
            "success": "The committee checks the tag and has to allow it. Highly commended.",
            "mild_success": "Allowed to compete, placed just behind the ferret.",
            "mild_failure": "A spaniel objects, and so does its owner.",
            "failure": "You've no tail, and this is raised at once.",
            "critical_failure": "The dog warden is on the committee and remembers he's owed a walk.",
            "effects": {"happiness": "+M", "social": "+S"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
