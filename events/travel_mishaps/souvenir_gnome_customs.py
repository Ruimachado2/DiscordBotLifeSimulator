# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   travel_gnome_relatives [travel_mishaps/gnome_family.py]: declare_the_gnome on a win (in 7 to 18 days)
# --- End of story links ---

# The Souvenir at Customs

EVENT = {
    "id": "travel_souvenir_gnome_customs",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Souvenir at Customs",
    "description": (
        "You bought a garden gnome on holiday. It seemed a good idea at the time. It is a metre tall, painted with a very smug face, and it is in your hand luggage.\n\nThe customs officer looks at the gnome. The gnome looks at the customs officer. 'Anything to declare?' she says."
    ),
    "options": [
        {
            "label": "Declare the gnome",
            "conduct": "honest",
            "description": "Honesty is the best policy.",
            "critical_success": "The officer is delighted, takes a photo with the gnome and waves you through with a free sticker.",
            "success": "She stamps a form, laughs once and lets you pass. The gnome gets a tiny passport stamp.",
            "mild_success": "You pay a small tax on the gnome and are on your way. It is a fair price.",
            "mild_failure": "You wait forty minutes while a supervisor decides what kind of thing a gnome is.",
            "failure": "The officer decides the gnome is a farm animal used for decoration, and you pay a fee for a licence.",
            "critical_failure": "The gnome is locked away for a week until someone can say it is well behaved. You pay a fee and fill in six forms.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"stress": "-S", "happiness": "+S", "money": "-XS"},
        },
        {
            "label": "Pretend it's a toddler",
            "conduct": "shifty",
            "description": "Put a hat on it. Carry it carefully.",
            "critical_success": "The officer says 'aww', offers the gnome a sweet and waves you through. You have never felt so trusted.",
            "success": "The disguise works long enough. You are through the gate before anyone looks twice.",
            "mild_success": "She is not fooled, but she is amused enough to let you through.",
            "mild_failure": "The gnome falls off your shoulder and bounces down the escalator. Nobody says anything.",
            "failure": "The officer asks for the toddler's name. You say 'Gerald'. The gnome is not Gerald and everyone knows it.",
            "critical_failure": "The officer asks the gnome to step to one side. You are escorted to a small room with a kettle.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "+XS", "social": "+S"},
        },
        {
            "label": "Leave the gnome at the airport",
            "description": "It was a mistake anyway.",
            "critical_success": "The gnome is adopted by the airport staff, who put it by the information desk, where it becomes a minor local hero. You feel strangely at peace.",
            "success": "You leave it on a bench with a note saying 'be kind'. A little sad, a lot lighter.",
            "mild_success": "You feel a little guilty, but the walk to the bus is much easier.",
            "mild_failure": "A cleaner follows you with the gnome saying 'you dropped this'. You take it back.",
            "failure": "The gnome is returned to you by security in a see-through bag. You pay for the bag.",
            "critical_failure": "The airport broadcasts 'Would the owner of the gnome please return to the desk?' three times. You do.",
            "checks": {"stress": -1},
            "money_lost": {"failure": "-XS"},
            "effects": {"stress": "-S", "happiness": "+XS"},
        },
        {
            "label": "Make a run for it",
            "description": "Sprint. Gnome under one arm.",
            "critical_success": "You jump over the barrier, reach the taxis and are home before the gnome is missed. For a short time you are the fastest person in the airport.",
            "success": "A burst of speed carries you to the exit. Security is more confused than angry.",
            "mild_success": "You get through the doors, out of breath, with the gnome's hat in your hand.",
            "mild_failure": "You trip over a suitcase and the gnome rolls across the floor, unbroken and smug.",
            "failure": "You are caught by a man on a luggage trolley, who is quite good at it.",
            "critical_failure": "The gnome's head comes off and you run through the airport carrying it, which is somehow worse.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "fitness": "+XS", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "travel_security_tray_pocket"}]},
                    "success": "You know this airport's security better than they'd like, ever since the marmalade. You're at the exit before anyone's up.",
                    "failure": "The officer remembers the marmalade. The man on the luggage trolley was waiting for you.",
                }
            ],
        },
    ],
}
