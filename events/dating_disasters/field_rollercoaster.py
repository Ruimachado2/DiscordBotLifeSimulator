# Farmer Gill's Thrill Ride

EVENT = {
    "id": "date_field_rollercoaster",
    "stages": ["teen", "young_adult", "adult"],
    "conditions": {"partner": "single"},
    "title": "Farmer Gill's Thrill Ride",
    "description": (
        "Your date has booked something 'adventurous': the Widowmaker 3000, "
        "a rollercoaster a farmer built in a field out of scaffolding, "
        "garden hoses and grudges.\n\n"
        "The safety bar is a rope. The man selling tickets is also the "
        "man selling plasters."
    ),
    "options": [
        {
            "label": "Ride the front car",
            "description": "Arms up. Eyes open. No regrets.",
            "critical_success": "You scream with joy the whole way round, then propose a second go. Your date falls for you on the loop-the-loop. You start dating.",
            "success": "You survive the loop-the-loop and stagger off laughing. Your date is smitten. You start dating.",
            "mild_success": "You survive, slightly green. Your date holds your hair while you're sick and says it's the best date they've ever had.",
            "mild_failure": "The car stops at the top for forty minutes. Your date runs out of things to say at minute six.",
            "failure": "The rope snaps on the second hill. You land in a haystack, then on a cow.",
            "critical_failure": "You go round the loop-the-loop and just keep going, over the hedge and into local legend.",
            "checks": {"health": 1, "fitness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": "-L", "stress": "+M"},
            "sets": {"partner": "dating"},
            "deadly": "Went round Farmer Gill's loop-the-loop and just kept going",
            "critical_success_sets": {"flags": ["mood_in_love"]},
        },
        {
            "label": "Hold their hand in the back car",
            "description": "The back car is safer. Probably.",
            "critical_success": "You hold hands all the way round and neither of you screams once. It feels like destiny. You start dating.",
            "success": "You hold hands, scream together and come off giggling. You start dating.",
            "mild_success": "You hold hands, but squeeze so hard you both need ice. You agree to a second date, somewhere flat.",
            "mild_failure": "You grab their hand at the drop and accidentally pull their glove off. It's never found. They never call.",
            "failure": "The back car comes off the track and rolls gently into the duck pond. You sit there in silence.",
            "critical_failure": "The back car uncouples and rolls three miles to the next village. Your date gets out in Lower Snoddington and stays there.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "sets": {"partner": "dating"},
        },
        {
            "label": "Suggest the tractor ride instead",
            "description": "It goes three miles an hour. Perfect.",
            "critical_success": "The tractor ride is weirdly magical: sunset, cows, a farmer singing folk songs. Your date says it's the nicest thing anyone has planned for them.",
            "success": "You trundle round the fields chatting. It's slow, sunny and lovely.",
            "mild_success": "The tractor ride is pleasant, apart from the smell. Nobody mentions the smell.",
            "mild_failure": "The tractor breaks down in the middle of the slurry field. You walk back. It's a long walk.",
            "failure": "Your date thinks you're boring and goes on the Widowmaker with the farmer instead. They seem very happy together.",
            "critical_failure": "The tractor gets stuck and you have to push it out of the mud while your date watches from the coaster, screaming happily.",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"happiness": "+S", "stress": "-M"},
        },
        {
            "label": "Inspect the ride first",
            "description": "Ask to see the safety certificate.",
            "critical_success": "You find every loose bolt and fix them with the farmer. He names the ride after you, and your date thinks you're a hero.",
            "success": "You spot the dodgy bits and suggest the café instead. Your date is grateful and buys you a scone.",
            "mild_success": "The farmer shows you a certificate drawn in crayon. You both laugh and go for chips instead.",
            "mild_failure": "The farmer is so offended by the question that he bans you from the field. Your date goes on without you.",
            "failure": "You lean on the scaffolding to look closer and the whole ride sways. Everyone in the queue blames you.",
            "critical_failure": "You pull one bolt to check it and the Widowmaker 3000 folds up like a deckchair. The farmer chases you off with a pitchfork.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "stress": "-S", "happiness": "+S"},
        },
    ],
}
