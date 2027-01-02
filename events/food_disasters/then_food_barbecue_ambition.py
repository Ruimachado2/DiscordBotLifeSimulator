# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_food_barbecue_ambition [food_disasters/after_food_barbecue_ambition.py]: send_it_a_care_parcel on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_food_barbecue_ambition, when "send_it_a_care_parcel" went well.

EVENT = {
    "id": "then_food_barbecue_ambition",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_food_barbecue_ambition",
        "option": "send_it_a_care_parcel",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "Launch Day",
    "description": "Your **care parcel to the training base** arrived, and your barbecue has carried on with its studies. A second letter has come from the space agency. It goes into space on Friday, and it has asked for you to do the countdown.",
    "options": [
        {
            "label": "Do the countdown",
            "description": "Ten numbers, in order, out loud.",
            "critical_success": "Your countdown is so moving that the whole base weeps. The barbecue waves a tong from the window.",
            "success": "Three, two, one, lift off. Perfect.",
            "mild_success": "You go from ten to one with a small wobble at six.",
            "mild_failure": "You skip seven and they have to start again.",
            "failure": "You sneeze at two and the launch waits for you.",
            "critical_failure": "You say 'lift off' at nine. The barbecue goes early with you leaning on the lid. You pass the clouds, then the Moon, and you do not come back.",
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "deadly": "Left for space on top of a barbecue",
        },
        {
            "label": "Watch from a deckchair",
            "description": "Binoculars and a sausage in its honour.",
            "critical_success": "You see it go over the sea front, trailing the most delicious smoke anyone has known.",
            "success": "A bright dot, a proud lump in your throat.",
            "mild_success": "Cloudy, but you definitely smelt it.",
            "mild_failure": "You look the wrong way at the important moment.",
            "failure": "It's postponed, and you have eaten all the sausages.",
            "critical_failure": "A gull takes your sausage at lift off and you see neither go.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Ask to go with it",
            "description": "Surely there is one spare seat.",
            "critical_success": "There isn't, but they make you Honorary Ground Crew and hand you a fine jacket.",
            "success": "They let you sit in the seat before launch, which is nearly as good.",
            "mild_success": "You get a sticker and a very polite no.",
            "mild_failure": "You fail the health check because of your knees.",
            "failure": "You're found hiding in the sausage locker.",
            "critical_failure": "You press something while asking. The launch is a day late and the agency sends an invoice.",
            "effects": {"happiness": "+M", "intelligence": "+S"},
            "failure_effects": {"stress": 20},
            "checks": {"health": 1},
            "money_lost": {"critical_failure": "-M"},
        },
    ],
}
