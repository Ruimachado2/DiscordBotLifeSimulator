# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_net_cactus_challenge [internet_fame/after_net_cactus_challenge.py]: make_a_video_telling_people_to_stop on a loss (in 2 to 8 days)
# --- End of story links ---

# The Cactus Challenge

EVENT = {
    "id": "net_cactus_challenge",
    "stages": ["teen", "young_adult"],
    "title": "The Cactus Challenge",
    "description": (
        "A new challenge is sweeping the internet: film yourself hugging a "
        "cactus for as long as you can while reciting the alphabet backwards. "
        "Everyone you know has done it. Some of them are still in plasters.\n\n"
        "Your phone is propped on a cereal box. The cactus in the garden centre is enormous and, frankly, looks up for it."
    ),
    "options": [
        {
            "label": "Hug the giant cactus",
            "description": "Go big or go home. Possibly in an ambulance.",
            "critical_success": "You hug it for a full minute and recite Z to A flawlessly. The video breaks the internet. The cactus gets its own fan page.",
            "success": "Forty seconds of pure commitment. You're the top video in the challenge. You'll be picking spines out for a week.",
            "mild_success": "Fifteen seconds and the alphabet falls apart at Q. Still, decent views.",
            "mild_failure": "You touch it once and scream. The video is just a scream. It does okay, for the wrong reasons.",
            "failure": "You trip into the cactus face first. The garden centre staff spend an afternoon with tweezers.",
            "critical_failure": "The cactus falls on you. You're pinned under it for an hour while your phone keeps recording. It's the most watched failure of the year.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"health": "-XL"},
            "deadly": "Did the Cactus Challenge. The cactus did not",
            "sets": {"flags": ["mood_viral"]},
        },
        {
            "label": "Hug a tiny cactus",
            "description": "It's technically a cactus.",
            "critical_success": "Your tiny-cactus video is so wholesome it starts a gentler trend. Millions hug tiny cacti. You're credited with saving lives.",
            "success": "The internet finds it adorable. You get lots of likes and no spines.",
            "mild_success": "Some people call it cheating, but most just say 'aww'.",
            "mild_failure": "The comments say 'coward'. Even your nan's account comments 'coward'.",
            "failure": "The tiny cactus has surprisingly big opinions. One spine, right in the thumb.",
            "critical_failure": "You sneeze and inhale the tiny cactus. Extremely awkward visit to the doctor.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-XS"},
        },
        {
            "label": "Make a video telling people to stop",
            "description": "A public service announcement nobody asked for.",
            "critical_success": "Your sensible video goes viral. Schools play it in assembly. The cacti of the nation breathe a sigh of relief.",
            "success": "Your video gets a lot of support and some grateful comments from people with plasters.",
            "mild_success": "A few hundred views. One person says it changed their mind. That's enough.",
            "mild_failure": "The video is turned into a meme with a cactus pasted onto your face.",
            "failure": "Everyone calls you boring. The challenge gets more popular out of spite.",
            "critical_failure": "Your video is remixed into a new challenge: hugging a cactus while telling people to stop. It's worse.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+S", "happiness": "+S", "stress": "-S"},
            "critical_success_sets": {"flags": ["mood_viral"]},
        },
        {
            "label": "Ignore it",
            "description": "You have a perfectly good life without cacti in it.",
            "critical_success": "You spend the day doing something lovely. Later you learn the trend has been banned. You were ahead of the curve.",
            "success": "You scroll past. Your skin remains entirely spine-free.",
            "mild_success": "You ignore it, mostly. You watch a few videos and wince a lot.",
            "mild_failure": "Your friends tag you in every cactus video until your phone buzzes like a wasp.",
            "failure": "Someone sends you a cactus in the post as a 'nudge'. It arrives in your hand.",
            "critical_failure": "You step on the cactus someone sent you, barefoot, at 2am.",
            "effects": {"stress": "-S", "happiness": "+XS"},
        },
    ],
}
