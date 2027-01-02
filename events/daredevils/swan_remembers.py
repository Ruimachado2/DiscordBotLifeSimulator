# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   dare_swan_egg [daredevils/swan_egg.py]: distract_gerald_with_bread on extreme failure or high failure or mild failure or mild success or high success (in 4 to 12 days); wade_out_and_touch_the_nest (in 4 to 12 days)
# --- End of story links ---

# Some days after the dare: Gerald the swan doesn't forget a face.

EVENT = {
    "id": "dare_swan_remembers",
    "stages": ["teen", "young_adult"],
    "once": True,
    "after": [
        {"event": "dare_swan_egg", "option": "wade_out_and_touch_the_nest", "in_days": [4, 12]},
        {
            "event": "dare_swan_egg",
            "option": "distract_gerald_with_bread",
            "outcome": ["loss", "mild_success", "success"],
            "in_days": [4, 12],
        },
    ],
    "title": "Gerald Remembers",
    "description": "Gerald the swan is at the end of your road. He has walked. Behind him are five fluffy cygnets, and he is looking from them to you in a way that suggests you owe somebody something.",
    "options": [
        {
            "label": "Apologise, formally",
            "description": "Bow. Lower than that.",
            "critical_success": "Gerald bows back. For the rest of the day no goose, duck or swan on the river dares look at you. The cygnets follow you to the shops.",
            "success": "He thinks about it, hisses once just to be proper and leads his family home.",
            "mild_success": "He accepts half the apology and takes your shoelace for the rest.",
            "mild_failure": "You bow and he uses the chance to attack.",
            "failure": "He hears you out, then hits you with a wing like a wet door.",
            "critical_failure": "He was waiting for you to bend over.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"health": "-M"},
            "standing": {"critical_success": {"geese": "+1"}},
            "critical_failure_effects": {"health": -30, "stress": 25},
        },
        {
            "label": "Babysit the cygnets",
            "description": "One afternoon, and you're even.",
            "critical_success": "All five learn to sit. Gerald is astonished and leaves you a very good feather.",
            "success": "You mind them in the paddling pool. A peaceful truce is declared.",
            "mild_success": "You get back four and a half hours later with five cygnets and no dignity.",
            "mild_failure": "One of them gets into the airing cupboard.",
            "failure": "They decide your trainers are their mum and won't give them back.",
            "critical_failure": "You count four. So does Gerald.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Run for the bus",
            "description": "Any bus.",
            "critical_success": "You leap on as the doors close. Gerald pecks the number plate and the driver salutes you.",
            "success": "You outpace him round the corner. He has children to think about.",
            "mild_success": "You lose a sock.",
            "mild_failure": "He gets on the bus too.",
            "failure": "There is no bus. There is only Gerald.",
            "critical_failure": "He is faster on land than anyone has ever said.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"health": "-M"},
        },
        {
            "label": "Stay indoors till he gives up",
            "description": "You have snacks.",
            "critical_success": "He waits an hour, then leaves a cygnet's drawing of you under the door. It's flattering.",
            "success": "By teatime he's gone home to make tea of his own.",
            "mild_success": "He leaves something on the step to show what he thinks.",
            "mild_failure": "He taps the window every time you sit down.",
            "failure": "He is still there on Thursday.",
            "critical_failure": "He has found the cat flap.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
