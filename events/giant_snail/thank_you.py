# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   giant_snail_front_garden [giant_snail/front_garden.py]: make_friends_with_it on a win (in 5 to 10 days)
# --- End of story links ---

# Some days later, a friend says goodbye properly.

EVENT = {
    "id": "giant_snail_thank_you",
    "title": "A Silvery Note",
    "once": True,
    "can_wait": True,
    "after": {
        "event": "giant_snail_front_garden",
        "option": "make_friends_with_it",
        "outcome": "win",
        "in_days": [5, 10],
    },
    "description": "The front garden is empty. Across the path, in a very neat silvery trail, is one word: THANKS. The trail carries on down the road, towards the hills.",
    "options": [
        {
            "label": "Follow it to say goodbye",
            "description": "It won't have got far.",
            "critical_success": "You catch it at the top of the hills. It gives you a pearl as big as a chestnut, and you sell it for a lot of money.",
            "success": "You walk beside it to the edge of the village and wave until it's over the hill. That takes all afternoon.",
            "mild_success": "You catch up, say goodbye and get a damp pat on the head.",
            "mild_failure": "You follow the wrong trail and say goodbye to a hosepipe.",
            "failure": "You slip on the trail and slide most of the way home.",
            "critical_failure": "You slide down the hill on your back, through a village fair.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "fitness": "+S"},
            "failure_effects": {"health": -15},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Frame a photo of the message",
            "description": "Before it rains.",
            "critical_success": "The photo is lovely. You feel oddly, completely at peace.",
            "success": "It comes out beautifully, and goes above the kettle.",
            "mild_success": "A bit blurry, but you know what it says.",
            "mild_failure": "It rains as you press the button.",
            "failure": "You've photographed your thumb.",
            "critical_failure": "You step back for a better angle and sit in the birdbath.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Leave a lettuce out, just in case",
            "description": "It knows the address.",
            "critical_success": "Next morning the lettuce is gone and your roses have never looked so well.",
            "success": "You feel better for doing it.",
            "mild_success": "A small snail has it. Close enough.",
            "mild_failure": "The lettuce wilts. So do you, a bit.",
            "failure": "A pigeon takes it while you're watching.",
            "critical_failure": "Every slug in the street turns up for it.",
            "checks": {"happiness": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
