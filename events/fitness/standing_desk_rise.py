# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_fitness_standing_desk_rise [fitness/after_fitness_standing_desk_rise.py]: try_to_make_it_stop_rising on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Standing Desk

EVENT = {
    "id": "fitness_standing_desk_rise",
    "conditions": {"flags": ["has_job"]},
    "stages": ["young_adult", "adult"],
    "title": "The Standing Desk",
    "description": (
        "Your workplace has installed a new standing desk. It has a "
        "button with an up arrow and a down arrow, and a small screen "
        "that says 'Hello, let us rise'.\n\n"
        "You press up. It rises, and keeps rising, with a gentle hum."
    ),
    "options": [
        {
            "label": "Stand up and work properly",
            "description": "A new, upright you.",
            "critical_success": "You stand all day and feel marvellous. By five your back has never felt better and a colleague asks to borrow your posture.",
            "success": "You stand for most of the day and feel sharper and a tiny bit taller. A good start.",
            "mild_success": "You stand until lunch and then sit, as the desk allows. It is a compromise.",
            "mild_failure": "Your feet hurt by eleven and you alternate legs like a flamingo. The report suffers.",
            "failure": "Your knees ache and you type three emails to the wrong person. You are tired by two.",
            "critical_failure": "You stand so long your legs wobble and you have to sit on the floor. A colleague takes a photo for the office newsletter.",
            "performance_lost": {"failure": "-S", "mild_failure": "-XS"},
            "checks": {"fitness": 1, "health": 1},
            "effects": {"fitness": "+M", "happiness": "+S", "stress": "+XS"},
        },
        {
            "label": "Try to make it stop rising",
            "description": "Press every button you can find.",
            "critical_success": "You find the one hidden switch that stops the desk and sets it at a perfect height. The facilities man salutes you.",
            "success": "A firm press on both arrows stops it at a comfortable level. The desk beeps in approval.",
            "mild_success": "It stops eventually, somewhere near your chin. You work with your arms raised like a sulky waiter.",
            "mild_failure": "You press the wrong button and it plays a short chime and then rises higher.",
            "failure": "The desk reaches the top and stays there. You type on tiptoe for the next hour.",
            "critical_failure": "The desk locks at its tallest. You are given a stool and a ladder and spend the afternoon typing from a perch.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "+S", "happiness": "-XS", "fitness": "+XS"},
        },
        {
            "label": "Call facilities",
            "description": "That is what they are for.",
            "critical_success": "The facilities man arrives with a tiny screwdriver, fixes the desk in a minute and gives you a biscuit for being polite.",
            "success": "Facilities fix it by lunch and thank you for reporting it so clearly.",
            "mild_success": "They send a form, then a man, then another form. The desk is back at normal height by Thursday.",
            "mild_failure": "Facilities say it is not their desk. It is, apparently, IT's desk. IT say the opposite.",
            "failure": "Nobody answers the phone and the desk rises a little more out of spite.",
            "critical_failure": "Facilities send the wrong man, who removes your chair. You stand all day, unwillingly, in front of everyone.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "social": "+XS"},
        },
        {
            "label": "Make a game of it",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "work_swivel_chair_derby"}]},
                    "success": "Derek from Accounts, veteran organiser of the chair derby, chalks a scoreboard. Within the hour half the floor is bobbing for points.",
                    "mild_success": "Only Derek joins in, and he takes it far too seriously.",
                    "failure": "Derek shouts 'Go!' just as you set your coffee down. It goes up with the desk, and then comes down on Derek.",
                }
            ],
            "description": "Pretend you are in a lift.",
            "critical_success": "You turn the desk's rising into a daily ritual and the whole office starts doing it. Morale is at a ten-year high.",
            "success": "Your colleagues join in and soon half the floor is bobbing up and down. It is oddly nice.",
            "mild_success": "A couple of people smile and one asks if you are all right. You say yes, politely.",
            "mild_failure": "Your boss walks by mid-bob and asks what you are doing. You say 'ergonomics'.",
            "failure": "You get the timing wrong and the desk goes up with your coffee on it. The coffee goes up too, briefly.",
            "critical_failure": "The desk reaches the ceiling tile, which falls out and lands on your head. The office claps, kindly.",
            "checks": {"happiness": 1, "social": 1},
            "effects": {"happiness": "+M", "social": "+S", "stress": "+XS"},
        },
        {
            "label": "Have a word, appliance to friend of appliances",
            "description": "You know people. Well, toasters.",
            "conditions": {"rep": {"appliances": {"min": 3}}},
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "critical_failure": "The desk says it has been asked to rise by the appliances' committee and takes your chair up with it.",
            "failure": "The desk listens politely and carries on rising.",
            "mild_failure": "It agrees to stop, at a height of its own choosing.",
            "mild_success": "It comes down to a sensible level and hums at you.",
            "success": "The desk has heard you're all right. It settles at exactly your elbow height.",
            "critical_success": "The desk adjusts itself to you all day, unasked, and tells the kettle you're a good one.",
        },
    ],
}
