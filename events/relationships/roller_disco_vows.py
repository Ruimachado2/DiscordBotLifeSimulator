# The Roller Disco Vow Renewal

EVENT = {
    "id": "rel_roller_disco_vows",
    "stages": ["teen", "young_adult"],
    "conditions": {"living": "parents"},
    "once": True,
    "title": "The Roller Disco Vow Renewal",
    "description": (
        "Your parents are renewing their wedding vows. At a roller disco. "
        "In matching sequinned tracksuits.\n\n"
        "Your mum wants you to be 'best skater'. Your dad has hired a "
        "smoke machine. Your whole school has somehow been invited."
    ),
    "options": [
        {
            "label": "Embrace it and skate",
            "description": "If you can't beat them, roll with them.",
            "critical_success": "You skate like a dream and lead the whole school in a conga on wheels. You're the coolest person in your year by Monday.",
            "success": "You glide around the rink with your parents. It's surprisingly lovely. Your friends think it's brilliant.",
            "mild_success": "You stay upright most of the time. Your mum cries happy tears. Your mates only laugh a little.",
            "mild_failure": "You fall over during the first dance and take your dad's toupee with you.",
            "failure": "You skate straight into the cake. The cake is three tiers and full of jam. So are you.",
            "critical_failure": "You fall, take out the DJ and the music stops. Your parents renew their vows to the sound of you crying.",
            "checks": {"fitness": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"health": "-S", "social": "-S"},
        },
        {
            "label": "Do the limbo on skates",
            "description": "The bar is very low. So are your standards.",
            "critical_success": "You limbo under a bar six inches off the floor. The rink goes silent, then explodes. Your parents carry you round on their shoulders.",
            "success": "You get under the bar to wild cheering. You are a legend now.",
            "mild_success": "You get under the bar, then can't get up. You spend the slow dance on your back, waving.",
            "mild_failure": "You knock the bar off with your forehead. It leaves a mark the exact shape of the bar.",
            "failure": "You slide under the bar, out of the fire exit and into the car park. You need stitches.",
            "critical_failure": "You limbo under a roller disco barrier at full speed and never come back up.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L"},
            "failure_effects": {"health": "-L"},
            "deadly": "Limboed under a roller disco barrier at full speed",
        },
        {
            "label": "Hide in the skate hire booth",
            "description": "It's dark. It smells of feet. It's safe.",
            "critical_success": "The skate hire man turns out to be a retired roller champion. He teaches you everything, and you come out at the end and steal the show.",
            "success": "You spend a peaceful evening sorting skates by size. Nobody finds you. Bliss.",
            "mild_success": "You hide well, but your mum spots you and waves every time she rolls past.",
            "mild_failure": "Your crush comes to hire skates. You're behind the counter. You have to measure their feet.",
            "failure": "Your dad finds you and announces your hiding place over the microphone. Everyone cheers.",
            "critical_failure": "You fall asleep among the skates and wake up locked in the rink overnight with the smoke machine still on.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M"},
        },
        {
            "label": "Give a speech",
            "description": "On skates. With a microphone. What could go wrong?",
            "critical_success": "Your speech is so touching that your parents cry, the DJ cries, and someone puts it on the internet. A million people cry.",
            "success": "A sweet, funny speech. Your parents hug you. Your friends say 'aww' without even being sarcastic.",
            "mild_success": "The speech is good, though you roll slowly backwards throughout and finish it from the other end of the rink.",
            "mild_failure": "You tell the story of how your parents met. Your gran has a different version. She shouts it.",
            "failure": "You roll off the stage mid-sentence. The microphone goes with you. So does your dignity.",
            "critical_failure": "You accidentally reveal that your dad forgot their first anniversary. The vows are paused for a discussion.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_sets": {"flags": ["mood_humiliated"]},
        },
    ],
}
