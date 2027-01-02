# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   travel_photobomber_every_photo [travel_mishaps/photobomber_every_photo.py]: post_them_with_a_caption, print_one_and_frame_it on a win (in 10 to 25 days)
# --- End of story links ---

# Follows the man in every holiday photo (travel_photobomber_every_photo).

EVENT = {
    "id": "travel_cagoule_in_your_street",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "title": "Yellow Raincoat",
    "description": "It's a dry day in your own street. At the bus stop, looking at nothing much, is a man in a yellow raincoat. You've seen him before: in the harbour, the market, the castle and the holiday photo you can't stop showing people.",
    "after": [
        {
            "event": "travel_photobomber_every_photo",
            "option": "print_one_and_frame_it",
            "outcome": "win",
            "in_days": [10, 25],
        },
        {
            "event": "travel_photobomber_every_photo",
            "option": "post_them_with_a_caption",
            "outcome": "win",
            "in_days": [10, 25],
        },
    ],
    "options": [
        {
            "label": "Say hello",
            "description": "You feel you know him.",
            "critical_success": "He says 'You've been in a lot of mine, too' and gives you an envelope of photos of yourself, all very flattering.",
            "success": "He nods as if you're an old friend and says it's nice to see you somewhere quiet.",
            "mild_success": "He says hello back and then the bus comes.",
            "mild_failure": "He thinks you want directions. You end up giving them in your own town, badly.",
            "failure": "A bus passes between you. He isn't there after it.",
            "critical_failure": "He says 'Not yet,' looks at his watch and walks off. You think about it for days.",
            "effects": {"happiness": "+S", "social": "+S"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Get in the background of his photo",
            "description": "Fair's fair.",
            "critical_success": "He takes one as you pose behind him. A week later it wins a prize, and he splits it with you.",
            "success": "You stand behind him beautifully. He laughs for the first time in any photograph.",
            "mild_success": "You're in it, but mostly just your ear.",
            "mild_failure": "He isn't taking a photo. You stand there posing at a bus.",
            "failure": "You step into the road to get the angle and are hooted at.",
            "critical_failure": "He has no camera. He has never had a camera. So who took all your photos?",
            "effects": {"happiness": "+M"},
            "checks": {"happiness": 1},
            "failure_effects": {"stress": "+S"},
            "critical_failure_effects": {"stress": 30},
        },
        {
            "label": "Walk the other way",
            "description": "Some things should stay in the background.",
            "critical_success": "He stays there. You have the best day you've had in weeks, and nothing is yellow.",
            "success": "You go round the block. When you look back, there is only the bus stop.",
            "mild_success": "You look back twice. He is looking at nothing.",
            "mild_failure": "He's at the other end of the block too, or somebody is.",
            "failure": "You walk into a lamp post while checking over your shoulder.",
            "critical_failure": "That evening you find him in the background of a video call.",
            "effects": {"stress": "-M"},
            "checks": {"stress": -1},
            "failure_effects": {"stress": "+XS", "health": "-XS"},
        },
    ],
}
