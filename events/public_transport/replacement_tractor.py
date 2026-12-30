# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_bus_replacement_tractor [public_transport/after_bus_replacement_tractor.py]: lead_the_passengers_in_song on a win (in 2 to 8 days)
#   after_bus_replacement_tractor_badly [public_transport/after_bus_replacement_tractor_badly.py]: lead_the_passengers_in_song on a loss (in 2 to 8 days)
# --- End of story links ---

# Replacement Tractor Service

EVENT = {
    "id": "bus_replacement_tractor",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Replacement Tractor Service",
    "description": "The railway apologises: there are no replacement buses either. The replacement for the replacement bus is a tractor towing a trailer with three kitchen chairs on it.\n\nThe farmer is called Phil and he has not been told where anyone is going.",
    "options": [
        {
            "label": "Claim the armchair",
            "description": "There is one good seat.",
            "critical_success": "You ride through the county like royalty. Villagers wave, and someone hands up a pie.",
            "success": "A comfortable, stately ride with excellent views into other people's gardens.",
            "mild_success": "You keep the chair, but share it with a sheep for the last mile.",
            "mild_failure": "The chair has a leg missing, which explains why it was free.",
            "failure": "You slide off the back at a corner and nobody tells Phil.",
            "critical_failure": "The chair and you part company into a slurry pit. Both sets of clothes are beyond saving.",
            "checks": {
                "fitness": 1,
            },
            "effects": {
                "happiness": "+M",
                "stress": "-S",
            },
            "failure_effects": {
                "health": "-S",
                "happiness": "-S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Lead the passengers in song",
            "description": "Morale matters.",
            "critical_success": "By the second village you're a travelling choir. A pub landlord offers you a fee to come back.",
            "success": "Everyone joins in, even Phil, who has a surprisingly tender baritone.",
            "mild_success": "Two people sing. One of them is asking you to stop, tunefully.",
            "mild_failure": "You only know the first line. You sing it for eleven miles.",
            "failure": "Phil stops the tractor until you're quiet.",
            "critical_failure": "The song frightens a herd of cows, which follows the trailer all the way, expressing opinions.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+L",
                "happiness": "+S",
            },
            "failure_effects": {
                "social": "-S",
                "stress": "+S",
            },
            "money_gained": {
                "critical_success": "+S",
            },
        },
        {
            "label": "Ring for a taxi",
            "description": "You have some dignity.",
            "critical_success": "The taxi is immaculate, warm and driven by someone who doesn't want to chat. Bliss.",
            "success": "You are home in twenty minutes, passing the tractor with a small wave.",
            "mild_success": "The taxi takes the scenic route, and charges for the scenery.",
            "mild_failure": "The taxi gets stuck behind Phil for the whole journey, meter running.",
            "failure": "The taxi doesn't come. You watch the tractor leave.",
            "critical_failure": "The taxi arrives, and it is also Phil. He has noted your attitude.",
            "effects": {
                "money": "-S",
                "stress": "-M",
            },
            "difficulty": "easy",
            "money_lost": {
                "mild_failure": "-XS",
            },
        },
        {
            "label": "Be the band",
            "description": "You know how a tuba part goes.",
            "critical_success": "Your oom is so fine that Phil drives in time to it and drops "
            "everyone at their own door. A hat is passed round.",
            "success": "Oom, pah, oom. The miles fly by and even the chairs seem happier.",
            "mild_success": "The passengers bear it well.",
            "mild_failure": "Phil joins in half a beat behind.",
            "failure": "You run out of breath at the first hill.",
            "critical_failure": "A bull answers, and wishes to meet the tuba.",
            "conditions": {
                "happened": [
                    {
                        "event": "bus_bandstand_tuba",
                        "option": "stand_at_the_back_and_go_oom",
                        "outcome": "win",
                    }
                ]
            },
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"social": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
