# A Strange Little Spider
# The start of the mutant spider story. Rare, and happens only once.

EVENT = {
    "id": "spider_bite",
    "sets": {"flags": ["spider_bitten"]},
    "weight": 0.3,
    "once": True,
    "title": "A Strange Little Spider",
    "description": (
        "On a tour of a university science lab, you notice that one of the glass tanks has a crack in it. A moment later, something tiny and glowing blue drops onto your hand and bites.\n\nIt stings. A lot. And the spider has disappeared."
    ),
    "options": [
        {
            "label": "Go to the hospital",
            "description": "Better safe than sorry.",
            "critical_success": "The doctors declare you the healthiest patient they have ever seen. Your blood samples glow so brightly the ward uses them as a night light.",
            "success": "The doctors find nothing wrong. Your blood samples, however, keep glowing.",
            "mild_success": "The doctors say you're fine, mostly. They'd just like to keep a jar of your blood, a hair, and to know where you'll be next Tuesday.",
            "mild_failure": "A doctor glances at the bite, says 'huh' and leaves. Nobody comes back. You go home after four hours with a lollipop.",
            "failure": "You wait six hours in the hospital emergency room and they send you home with a plaster.",
            "critical_failure": "The hospital mixes up your notes and you're nearly operated on for an ingrown toenail. You escape in a gown, still bitten, still faintly glowing.",
            "checks": {"money": 1},
            "effects": {"health": "+M", "stress": "-XS", "money": "-XS"},
        },
        {
            "label": "Ignore it",
            "description": "It's just a spider bite.",
            "critical_success": "By evening the bite has vanished and you feel incredible. You run up four flights of stairs without noticing and catch a fly with your bare hand.",
            "success": "The swelling goes down by evening. You feel oddly energetic.",
            "mild_success": "The swelling goes down, mostly. Your hand is a bit sticky and you keep catching yourself staring at the corners of the room.",
            "mild_failure": "Your hand swells to the size of a melon and stays that way for two days. You make all your phone calls on speaker.",
            "failure": "You spend the night with a burning fever and strange dreams of webs.",
            "critical_failure": "The fever is so wild you sleepwalk out of the house and wake up wrapped in your neighbour's net curtains, dangling from a lamppost.",
            "checks": {"health": 1},
            "effects": {"health": "+XS", "stress": "-XS"},
        },
        {
            "label": "Catch the spider",
            "description": "Science demands answers.",
            "critical_success": "You catch the spider in a teacup in one smooth move. The lab names a research project after you and lets you wear the white coat.",
            "success": "You trap it in a cup and the lab staff are very interested in your story.",
            "mild_success": "You trap the spider, but it spins a web across the cup that clearly spells 'NO'. The lab staff are fascinated. You are mildly unnerved.",
            "mild_failure": "You chase the spider round the lab for an hour and catch a very surprised young trainee instead. The spider watches from the ceiling.",
            "failure": "It bites you again. Twice.",
            "critical_failure": "You knock over a whole shelf of tanks trying to catch it. Forty more glowing spiders are now loose, and they all seem to know your name.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "stress": "+S"},
        },
        {
            "label": "Post about it online",
            "description": '"Got bit by a glowing spider lol"',
            "critical_success": "Your post goes global. A late-night chat show wants you, a band writes a song called 'Glowing Bite', and the lab quietly starts following you.",
            "success": "Your post blows up. Everyone wants to know what happens next.",
            "mild_success": "The post gets a few hundred likes, mostly from people asking if you've tried turning it off and on again.",
            "mild_failure": "The post gets three likes, one of them from the lab's lawyer. The only comment says 'pics or it didn't happen'.",
            "failure": "The lab asks you to delete the post. Their lawyers ask more firmly.",
            "critical_failure": "Your post is flagged as fake, your account is suspended, and your only remaining follower is an account called GlowingSpider_Official.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
        },
    ],
}
