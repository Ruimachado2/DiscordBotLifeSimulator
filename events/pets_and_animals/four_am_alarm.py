# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_pet_four_am_alarm [pets_and_animals/after_pet_four_am_alarm.py]: shut_the_bedroom_door on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Four A.M. Alarm

EVENT = {
    "id": "pet_four_am_alarm",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Four A.M. Alarm",
    "description": (
        "At exactly 4:00 a.m., {pet} stands on your chest and announces "
        "that breakfast is in the national interest. This has been going on "
        "for nine days. {pet} is very punctual.\n\n"
        "You have started waking up at 3:59 on your own, out of fear."
    ),
    "conditions": {"pets": {"min": 1}},
    "options": [
        {
            "label": "Move breakfast later, a little each day",
            "description": "A gentle, sensible, scientific nudge.",
            "critical_success": "By the end of the week {pet} is eating at a civilised eight. They seem proud, as if it was their idea all along.",
            "success": "{pet} agrees to a 6:30 start, with the occasional sulk at 6:29. You can live with that.",
            "mild_success": "{pet} accepts 5:00. It's still dark but you do get to sleep through the first alarm.",
            "mild_failure": "You push breakfast back to 4:15 and {pet} notices. They add a quarter-hour of shouting for the delay.",
            "failure": "{pet} treats the delay as a betrayal and wakes you at 3:30 for a formal complaint.",
            "critical_failure": "{pet} now wakes you at 3:00, 3:30 and 4:00 so as not to miss anything.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Buy an automatic feeder",
            "description": "A bowl that opens itself. What could go wrong?",
            "critical_success": "The feeder works perfectly, {pet} adores it and you sleep right through for the first time in ages. You take a victory lap round the house at nine.",
            "success": "The feeder drops breakfast at 6:00 on the dot. {pet} is suspicious but eats it.",
            "mild_success": "The feeder works, but {pet} also wakes you up to watch it work. Progress, of a kind.",
            "mild_failure": "The feeder jams at 4:05 and sounds like a small tractor. You and {pet} stare at it together in the dark.",
            "failure": "{pet} works out how to open it and eats the whole week's supply by Tuesday. You still get woken at four.",
            "critical_failure": "The feeder empties the entire bag onto the floor at 4:00 a.m. {pet} is overjoyed. The neighbours hear your reaction.",
            "checks": {"money": 1, "intelligence": 1},
            "effects": {"money": "-S", "stress": "-S"},
        },
        {
            "label": "Shut the bedroom door",
            "description": "Firm boundaries. In theory.",
            "critical_success": "{pet} sulks outside for ten minutes, gives up and goes to sleep on the landing. You sleep like a king.",
            "success": "The door holds. {pet} yells through it for a while, then goes quiet. You wake up refreshed and slightly guilty.",
            "mild_success": "You get two more hours of sleep, but the door is covered in scratch marks and tragic sighs.",
            "mild_failure": "{pet} sits outside the door and howls the whole time. You sleep, but badly, and with a sense of shame.",
            "failure": "{pet} discovers they can open the door handle. You wake to a deeply smug face at 4:01.",
            "critical_failure": "{pet} leaves you alone, then wakes the entire house at 4:00 with a personal tour of the pans cupboard.",
            "checks": {"health": 1, "stress": -1},
            "money_lost": {"mild_success": "-XS"},
            "effects": {"health": "+S", "stress": "+XS"},
        },
        {
            "label": "Give in and enjoy the sunrise",
            "description": "If you can't beat them, get up.",
            "critical_success": "You take {pet} for a dawn walk and find the most beautiful morning of the year. You come home feeling fit and weirdly smug.",
            "success": "Four a.m. isn't so bad with a cup of tea and a view. You get a lot done before the rest of the world wakes up.",
            "mild_success": "You see a sunrise, enjoy a quiet hour and nod off at your desk by lunchtime.",
            "mild_failure": "You feel virtuous at 4:30 and dreadful by noon. {pet} naps all afternoon without a care.",
            "failure": "You are so tired by afternoon you put the milk in the cupboard and the kettle in the fridge.",
            "critical_failure": "You fall asleep in the middle of the day on a bench. {pet} stays on guard and then tells every passing dog.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "mild_success": "You see a sunrise, enjoy a quiet hour and nod off on the sofa by lunchtime.",
                }
            ],
            "checks": {"health": 1, "fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+S", "stress": "+XS"},
        },
        {
            "label": "Let the goose take the four o'clock shift",
            "description": "Somebody in this house should earn their keep.",
            "conditions": {"flags": ["goose_lodger"]},
            "critical_success": "The goose serves breakfast at four, hisses {pet} back to bed and never wakes you. Worth every loaf.",
            "success": "The goose handles it. You sleep until a gloriously late seven.",
            "mild_success": "It works, though the goose invoices you in bread.",
            "mild_failure": "Now two of them stand on your chest.",
            "failure": "The goose eats the breakfast and {pet} comes to you to complain.",
            "critical_failure": "The goose invites friends for four o'clock. Every night.",
            "checks": {"stress": -1},
            "effects": {"health": "+S", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
