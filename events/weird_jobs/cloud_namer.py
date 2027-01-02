# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   wx_ministry_cloud [weather/ministry_cloud.py]: give_them_grand_names on a win (in 6 to 16 days)
# --- End of story links ---

# The Ministry of Clouds

EVENT = {
    "id": "job_cloud_namer",
    "stages": ["young_adult", "adult"],
    "title": "The Ministry of Clouds",
    "description": (
        "You've landed a job at the Ministry of Clouds, a government department nobody "
        "has heard of. Your role: name every cloud that drifts over the county and enter it "
        "in a big leather ledger. The ledger is 4,000 years old.\n\n"
        "Your supervisor, Mrs Pemberton-Fogg, warns you never to give two clouds the same name. "
        "'They get confused,' she says, 'and then it rains.'"
    ),
    "options": [
        {
            "label": "Give them grand names",
            "description": "Sir Fluffington. Duchess Drizzlewick.",
            "critical_success": "The clouds love their noble names and arrange themselves into a coat of arms over the town. Mrs Pemberton-Fogg cries.",
            "success": "Your names are so lovely that the clouds float more proudly. The weather is gorgeous all week. You get a bonus.",
            "mild_success": "The clouds seem pleased, though one called Lord Nimbus has started drifting about as if he's better than the others.",
            "mild_failure": "You run out of names by lunch and start calling them all Gary. It drizzles, mildly.",
            "failure": "You name two clouds Duchess Drizzlewick by mistake. They argue. It hails for three days.",
            "critical_failure": "A cloud takes offence at its name and follows you home, raining on you personally, for a fortnight.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"happiness": "+M", "money": "+S"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"children": {"min": 1}},
                    "success": "You name the finest one after {child}. It follows {child} about all week, looking pleased, and you get a bonus.",
                    "mild_success": "The cloud named after {child} is mostly drizzle. {child} is thrilled regardless.",
                    "failure": "You name two clouds after {child} by mistake. They argue over which is the real one. It hails.",
                }
            ],
        },
        {
            "label": "Stick to the official system",
            "description": "Cloud 4,127-B. Cloud 4,127-C. And so on.",
            "critical_success": "Your ledger is so neat the Ministry promotes you to Senior Cloud Registrar, with a parasol and a pension.",
            "success": "Mrs Pemberton-Fogg is impressed by your tidy ledger. You're given the window seat, which is a great honour here.",
            "mild_success": "The ledger is tidy but boring. The clouds look faintly disappointed as they drift by.",
            "mild_failure": "You smudge the ink. Cloud 4,127-B is now Cloud 4,I27-8. It seems lost.",
            "failure": "The numbers bore the clouds so much they stop moving. The county is grey and still for a week.",
            "critical_failure": "You spill tea on the 4,000-year-old ledger. Every cloud forgets its name at once. It pours for a month.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"money": "+S", "stress": "-S"},
        },
        {
            "label": "Take a long lunch in the park",
            "description": "You can see the clouds from a bench.",
            "critical_success": "Lying on the grass, you name forty clouds in an hour and have the best nap of your life. You've never got so much done.",
            "success": "A lovely lunch watching clouds go by. You name a few and feel more relaxed than you have in years.",
            "mild_success": "You name three clouds and a duck, which doesn't count. Still, a nice sandwich.",
            "mild_failure": "You fall asleep and miss a whole storm coming. Mrs Pemberton-Fogg is disappointed.",
            "failure": "While you're napping, an unnamed cloud slips past. You lose a day's pay.",
            "critical_failure": "An unnamed cloud parks over the Ministry in protest. The building is fogbound until you apologise.",
            "checks": {"stress": -1},
            "money_lost": {"failure": "-S"},
            "effects": {"happiness": "+S", "stress": "-M"},
        },
        {
            "label": "Climb the weather mast",
            "description": "Get a closer look. Really close.",
            "critical_success": "From the top of the mast you name a brand-new type of cloud. It's named after you. Scientists queue to shake your hand.",
            "success": "You get a breathtaking view and name a hundred clouds before tea. The Ministry is stunned.",
            "mild_success": "You reach the top, name a few clouds and spend the next hour working out how to get down.",
            "mild_failure": "Halfway up, a cloud drifts in and you can't see a thing. You come down damp and nameless.",
            "failure": "A gust swings you round the mast like a flag. You're rescued by a man with a lifting machine and strong opinions.",
            "critical_failure": "You reach the top just as a thundercloud you named 'Wee Puff' turns out to be very bad-tempered.",
            "checks": {"health": 1, "fitness": 1},
            "difficulty": "hard",
            "effects": {"intelligence": "+M", "happiness": "+L"},
            "failure_effects": {"health": -30},
            "deadly": "Fell off a weather mast trying to name a cumulus",
        },
        {
            "label": "Bring your own cloud to work",
            "description": "It already answers to its name.",
            "critical_success": "Your cloud trains the others. The county has perfect weather and you have a bonus.",
            "success": "It rounds up strays all morning. Mrs Pemberton-Fogg is delighted.",
            "mild_success": "It helps, then rains in the ink.",
            "mild_failure": "It gets jealous of every new name.",
            "failure": "It runs off with a big white cloud and takes the ledger's bookmark.",
            "critical_failure": "It starts a fight. Three days of hail, and you're holding the lead.",
            "conditions": {
                "happened": [{"event": "wx_own_cloud", "option": "befriend", "outcome": "win"}]
            },
            "effects": {"happiness": "+M", "money": "+S"},
        },
    ],
}
