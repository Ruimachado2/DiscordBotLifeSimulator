# The Window Watcher

EVENT = {
    "id": "pet_window_watcher",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Window Watcher",
    "description": (
        "{pet} has found a new job: watching the street from the front window. They sit very still, following every person who walks past with a serious face, and give a short, sharp bark or cry for each one.\n\nThe postman has been noted. So has a man with a ladder. Nobody has asked for the report."
    ),
    "conditions": {"pets": {"min": 1}},
    "options": [
        {
            "label": "Join the watch",
            "text_variants": [
                {
                    "conditions": {"flags": ["item_artefact_orrery"]},
                    "success": "You watch together, your little model of the planets ticking on the windowsill. You have never felt more relaxed.",
                    "failure": "The model of the planets clicks just as the postman passes. {pet} takes this as an emergency.",
                }
            ],
            "description": "Pull up a chair. Bring a biscuit.",
            "critical_success": "You and {pet} spot a distant squirrel doing a flip. You both sit there, thrilled. It is the best afternoon in weeks.",
            "success": "You spend an hour watching the street. {pet} leans on you the whole time, and you have never felt more relaxed.",
            "mild_success": "Nothing happens for a long time, then a bin lorry comes. {pet} reports it with great pride.",
            "mild_failure": "You fall asleep in the chair. {pet} gives a report to the empty room.",
            "failure": "A neighbour waves at the window. You wave back. {pet} is furious at the interruption.",
            "critical_failure": "You wave at a stranger by mistake, and they think you are being friendly. They knock to say hello.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
        },
        {
            "label": "Draw the curtains",
            "description": "Take away the temptation.",
            "critical_success": "{pet} accepts the dark calmly and takes a lovely nap. The house is quiet for the first time in days.",
            "success": "The curtains go shut and {pet} wanders off for a sulk and a snack. Peace is restored.",
            "mild_success": "{pet} finds a gap in the curtains and carries on watching, much more quietly.",
            "mild_failure": "{pet} squeezes behind the curtain and sits there, as a lump, giving muffled reports.",
            "failure": "The curtain rail comes off the wall under {pet}'s weight. The street can now see everything.",
            "critical_failure": "{pet} tears the curtain on the way up. Now it's a window with a flag, and a bill.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S", "money": "-XS"},
        },
        {
            "label": "Make a proper chart",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "neighbour_watch_newsletter"}]},
                    "success": "Your chart of who came and went is so neat that the Neighbourhood Watch asks to print it. {pet} approves, loudly.",
                    "critical_success": "The Watch makes you their Chief Observer and gives {pet} page one of the newsletter.",
                    "failure": "Your chart ends up in the newsletter as evidence of suspicious behaviour. Page three again.",
                }
            ],
            "description": "Log what {pet} sees. Make it official.",
            "critical_success": "Your chart is so good that you spot a pattern: the milkman is always three minutes late. You feel like an inspector.",
            "success": "You fill in a neat chart of who comes and goes. It is oddly satisfying, and {pet} approves, loudly.",
            "mild_success": "The chart is half full by lunchtime. It's a mix of postmen, pigeons and one confused tourist.",
            "mild_failure": "{pet} knocks the chart off the windowsill and sits on the notes. It is all lost.",
            "failure": "You note down too many things. By evening you have a list that looks suspicious to anyone who reads it.",
            "critical_failure": "A neighbour sees you holding a clipboard at the window and calls the council. You explain it was for {pet}.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+S", "social": "-XS"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Take {pet} for a real walk",
            "description": "Let them see the street from the inside.",
            "critical_success": "{pet} inspects every lamppost and gets a pat from three strangers. They come home very proud and sleep very deeply.",
            "success": "The walk is a delight. {pet} reports on the neighbourhood in person, and you both get a bit fitter.",
            "mild_success": "A good outing, though {pet} spends most of it staring at the postman from a closer range.",
            "mild_failure": "{pet} is so excited that the walk is mostly standing still and pulling. You come home out of breath.",
            "failure": "It rains five minutes in. {pet} refuses to go any further and you carry them the whole way home.",
            "critical_failure": "{pet} meets the man with the ladder, and then insists on following him down the road for a mile.",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"fitness": "+S", "happiness": "+S"},
        },
    ],
}
