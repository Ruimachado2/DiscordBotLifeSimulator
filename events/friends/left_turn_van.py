# The Van That Only Turns Left

EVENT = {
    "id": "friend_left_turn_van",
    "stages": ["young_adult"],
    "title": "The Van That Only Turns Left",
    "description": (
        "Your mates bought a camper van for a road trip. It cost £90, smells "
        "of wet dog and only turns left. To go right, you have to turn left "
        "three times.\n\n"
        "You've been driving round the same roundabout for two hours. "
        "Somebody in the back says 'are we nearly there?'"
    ),
    "options": [
        {
            "label": "Go full speed on the motorway",
            "conditions": {"experiences": ["driving"]},
            "description": "Motorways are straight. Mostly.",
            "critical_success": "You reach the coast by sunset with the windows down and the music loud. The best road trip of your lives.",
            "success": "No right turns needed for 200 miles. You reach the seaside, grinning and slightly deaf.",
            "mild_success": "You get there, eventually, after a long detour through three counties and one very confusing ferry.",
            "mild_failure": "The exit is on the right. You spend the night going round a service station, eating sad sandwiches.",
            "failure": "The van overheats on the hard shoulder and a door falls off. You all hitch home in a lorry full of turnips.",
            "critical_failure": "The van takes a final, decisive left turn off a viaduct, and none of you were wearing seatbelts.",
            "checks": {"stress": -1, "intelligence": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+XL", "social": "+L", "stress": "+S"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Took one left turn too many off a viaduct",
        },
        {
            "label": "Camp on the roundabout",
            "description": "It's quite nice in the middle, actually.",
            "critical_success": "The roundabout has a lovely flower bed, and the council crowns you 'guests of the month'. You get free tea for a week.",
            "success": "You toast marshmallows on the roundabout as cars go past and honk. It's weirdly perfect.",
            "mild_success": "The roundabout is fine, if loud. Your mates still call it 'the best worst holiday'.",
            "mild_failure": "The sprinklers come on at midnight. Everybody's sleeping bag is soaked, and the van sulks.",
            "failure": "The police move you on. It takes you an hour to leave the roundabout, turning left the whole time.",
            "critical_failure": "A lorry clips the van and spins it like a top. Nobody's hurt, but your mates never trust you to plan anything again.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "standing": {"critical_success": {"council": "+1"}},
        },
        {
            "label": "Fix the steering",
            "description": "There's a toolbox under the seat. Somewhere.",
            "critical_success": "You fix it and also teach the van to turn right, park itself and play the radio without the aerial. A genius on wheels.",
            "success": "A good whack with a spanner and the van can turn right. Your mates carry you around the car park in triumph.",
            "mild_success": "The van turns right now, but it also honks whenever it does. Everyone gets used to it.",
            "mild_failure": "Now the van only turns right. You're back on the roundabout, going the other way.",
            "failure": "You remove a part that turns out to be important. The van now only reverses.",
            "critical_failure": "The engine bursts into flames, but cheerfully. You all toast marshmallows on what's left and walk home.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "failure_effects": {"money": "-S"},
        },
        {
            "label": "Get the train",
            "description": "Abandon ship. Bring the snacks.",
            "critical_success": "The train is empty, the sun is out and a conductor gives you all free upgrades because you 'seem like you've been through it'.",
            "success": "The train gets you there in an hour. You've no van but plenty of holiday.",
            "mild_success": "The train is delayed but arrives. The van is still on the roundabout, now a local landmark.",
            "mild_failure": "Replacement bus service. You arrive at midnight, smelling of the bus.",
            "failure": "The trains are on strike, so you walk back to the van, which has been turned into a café by strangers.",
            "critical_failure": "You get on the wrong train and wake up in a town where everyone has your name. It's unsettling, and the tickets weren't cheap.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"happiness": "+S", "stress": "-S", "money": "-S"},
        },
        {
            "label": "Embrace the left",
            "description": "Go wherever the van wants.",
            "critical_success": "The van takes you to a hidden beach that isn't on any map. You all swear to keep it secret for ever.",
            "success": "A series of left turns leads to a charming village with a festival on. Pure accidental joy.",
            "mild_success": "You end up in a garden centre. You buy a cactus. It's fine. It's an adventure.",
            "mild_failure": "Left, left, left, and you're back at home. The road trip lasted forty minutes.",
            "failure": "You end up in a cul-de-sac with no way to turn left out. You live there for three days.",
            "critical_failure": "The van leads you into a car wash that it then refuses to leave. You're cleaned, a lot.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
        },
    ],
}
