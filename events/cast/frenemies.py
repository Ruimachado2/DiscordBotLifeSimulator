# When the rival likes you enough, the rivalry turns into something else.

EVENT = {
    "id": "cast_frenemies",
    "title": "Rivals or Friends?",
    "description": (
        "{rival} has turned up at your door with a bottle of fizz and an awkward smile. "
        "'So,' they say, 'I've been thinking. All that competing. What if we... "
        "didn't? What if we were friends?'\n\n"
        "They are holding out a friendship bracelet. It's better made than anything you've ever made."
    ),
    "conditions": {"cast": {"rival": {"min": 4}}, "flags": ["-best_friend"]},
    "weight": 3,
    "options": [
        {
            "label": "Become best friends",
            "description": "The greatest rivals make the greatest friends.",
            "critical_success": "You and {rival} become inseparable. You still compete at everything, but now you cheer each other on. You've found your best friend.",
            "success": "You put on the bracelet. From now on, {rival} is the first person you call. They still beat you at everything.",
            "mild_success": "You become friends, mostly. You still check whose doorstep looks better every morning.",
            "mild_failure": "You try, but within an hour you're competing over who pours the fizz better. Maybe one day.",
            "failure": "You both try to give a better friendship speech than the other, and it turns into an argument.",
            "critical_failure": "You accept, then beat {rival} at board games all night. They leave without the bracelet.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+L"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"flags": ["best_friend"], "cast": {"rival": "friend"}},
            "failure_sets": {"cast": {"rival": "-2"}},
        },
        {
            "label": "Stay rivals, but friendly",
            "description": "The competition is the fun part.",
            "critical_success": "You shake hands on a lifelong friendly rivalry. Monthly contests, a shared trophy and a lot of laughs.",
            "success": "You agree to keep competing, but never before breakfast. It's the best of both worlds.",
            "mild_success": "You keep the rivalry going, but it's gentler now. Mostly.",
            "mild_failure": "You agree to a 'friendly' rivalry. Within a week it's not friendly at all.",
            "failure": "The friendly rivalry lasts until the first contest, which you both cheat at.",
            "critical_failure": "You win the first friendly contest by a mile and do a victory dance. {rival} declares war again.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "failure_sets": {"cast": {"rival": "-3"}},
        },
        {
            "label": "Say no",
            "description": "It's a trick. It has to be.",
            "critical_success": "You say no so politely that {rival} isn't even hurt. They leave you the fizz anyway. You drink it, suspiciously.",
            "success": "You decline. {rival} nods slowly and leaves. Things are quiet, which is nice, and a bit lonely.",
            "mild_success": "You say no. {rival} says 'fair enough' and you both go back to ignoring each other.",
            "mild_failure": "You say no and {rival} looks genuinely hurt. You feel terrible for a week.",
            "failure": "You say no and close the door. {rival} takes the bracelet personally. The rivalry is back on.",
            "critical_failure": "You say no and laugh. {rival} throws the bracelet in your hedge and declares eternal war.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"cast": {"rival": "-1"}},
            "failure_sets": {"cast": {"rival": "-5"}},
        },
    ],
}
