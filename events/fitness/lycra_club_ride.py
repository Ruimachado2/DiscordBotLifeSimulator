# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_fitness_lycra_club_ride [fitness/after_fitness_lycra_club_ride.py]: join_the_main_group on a loss (in 2 to 8 days)
#   after_fitness_lycra_club_ride_well [fitness/after_fitness_lycra_club_ride_well.py]: join_the_main_group on a win (in 2 to 8 days)
# --- End of story links ---

# The Club Ride

EVENT = {
    "id": "fitness_lycra_club_ride",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Sunday Club Ride",
    "description": (
        "The Little Grumbling Cycling Club meets at the garage at eight. They all wear matching lycra sports clothes, they all have names like 'Big Keith' and they have invited you for a 'gentle thirty miles'.\n\nNobody has told you what gentle means to them. Keith is already looking at your tyres."
    ),
    "options": [
        {
            "label": "Join the main group",
            "description": "Keep up. Somehow.",
            "critical_success": "You stay right behind Big Keith for twenty miles and finish first up the last hill. The club gives you a jersey and a lot of respect.",
            "success": "A tough but wonderful ride. You keep up with the group and enjoy a very large breakfast at the end.",
            "mild_success": "The others leave you behind at mile twenty, but you still make it home. Keith says you're 'a trier', which you take as praise.",
            "mild_failure": "The others leave you behind at mile five and you spend the day following the banana skins they dropped.",
            "failure": "Your chain comes off and you are left standing in a lay-by, covered in oil, waving at the pack.",
            "critical_failure": "You ride into the back of the group, bounce off Big Keith, who doesn't move at all, and go over the sea wall, bike and everything.",
            "deadly": "Rode into Big Keith at thirty miles an hour",
            "checks": {"fitness": 1, "health": 1},
            "effects": {"fitness": "+L", "social": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-S"},
            "text_variants": [
                {
                    "conditions": {"experiences": ["ran_a_10k"]},
                    "success": "Your running has made your lungs strong, on a bike too. You keep up and earn an enormous breakfast.",
                    "mild_success": "'He runs,' someone says of you, which explains it. You're left behind at mile twenty but get home.",
                    "failure": "Running never needed a chain. Yours comes off and you stand in a lay-by, covered in oil.",
                },
            ],
        },
        {
            "label": "Ride with the slow group",
            "description": "A fine, friendly pace.",
            "critical_success": "The slow group is the best group. You get a sunny café stop, a long chat and the most beautiful scones in the county.",
            "success": "A gentle ride, a great view and a long talk with a retired dentist called Pauline. You are in love with cycling now.",
            "mild_success": "You go at a steady pace and finish fresh. Pauline says you 'have potential'.",
            "mild_failure": "The slow group is so slow it stops for a nap. You end up napping with them.",
            "failure": "You take a wrong turn with the slow group and end up in a village nobody has heard of.",
            "critical_failure": "The slow group gets lost entirely. You all ride in a circle for two hours and finish a mile from the start.",
            "checks": {"social": 1},
            "effects": {"fitness": "+M", "social": "+M", "stress": "-S"},
        },
        {
            "label": "Buy the full kit first",
            "description": "Look the part.",
            "critical_success": "The kit makes you look like a pro, and the club is impressed. Somehow, you ride better too, and Keith says it must be the shorts.",
            "success": "You look great. The padded shorts are a revelation and the club's approval is warm.",
            "mild_success": "You look fine, if a touch shiny. The shorts are a bit tight and you stay on your feet a lot.",
            "mild_failure": "You wear the shorts back to front. Nobody tells you until the café.",
            "failure": "The jersey has a pocket for everything but you cannot reach any of them. You also have no breakfast.",
            "critical_failure": "The helmet is tiny, the shorts are huge, and every dog on the route barks. Your face is bright red the whole ride.",
            "checks": {"happiness": 1},
            "effects": {"money": "-S", "happiness": "+M", "social": "+S"},
        },
        {
            "label": "Wave them off and have a lie-in",
            "description": "The ride will be there next week.",
            "critical_success": "You sleep ten glorious hours. When you wake up the sun is out and the club has sent you a photo of a very large cake.",
            "success": "A deep, warm lie-in and a slow breakfast. You feel rested and unashamed.",
            "mild_success": "You sleep in, then feel faintly guilty for the rest of the morning. It is still a good morning.",
            "mild_failure": "You sleep too late and feel groggy. The rest of the day is a bit grey.",
            "failure": "A text from Keith says, 'Missed you!' with a very long list of every hill. You feel bad.",
            "critical_failure": "You oversleep, miss a family video call and spend the afternoon explaining where you were.",
            "checks": {"happiness": 1, "stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
        },
    ],
}
