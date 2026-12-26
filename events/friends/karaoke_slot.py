# The Karaoke Slot

EVENT = {
    "id": "friend_karaoke_slot",
    "stages": ["young_adult", "adult"],
    "title": "The Karaoke Slot",
    "description": (
        "Your friends have booked you a karaoke slot at the pub without "
        "asking. Your name is on the screen, in bright letters, and the "
        "song is a power ballad with a key change in the last chorus.\n\n"
        "The whole room is clapping politely. Somebody has already started "
        "filming."
    ),
    "options": [
        {
            "label": "Give it everything",
            "description": "Hand on heart. Eyes closed.",
            "critical_success": "The key change lands like a rocket. The pub is on its feet, a stranger cries and the landlord offers you a free drink for life.",
            "success": "You nail the big note, mostly. The room cheers and your friends are quietly proud.",
            "mild_success": "Some of it's lovely, some is a cat in a bag. The applause is warm.",
            "mild_failure": "You start too high and run out of air. The room is kind and slightly baffled.",
            "failure": "The key change breaks you. A dog outside starts howling in harmony.",
            "critical_failure": "You hit the high note and a glass shatters at the bar. Someone starts a petition.",
            "checks": {"social": 1, "health": 1},
            "effects": {"happiness": "+L", "social": "+M"},
        },
        {
            "label": "Turn it into a comedy bit",
            "description": "Talk through the lyrics. Do voices.",
            "critical_success": "You turn it into stand-up. The room roars, and the host asks you to come back every week.",
            "success": "The room laughs in the right places. You take a deep bow.",
            "mild_success": "A few groans and a few laughs. You finish with a flourish and an empty glass.",
            "mild_failure": "The bit is funnier in your head. A man at the back coughs.",
            "failure": "Nobody laughs and the backing track plays on, merciless.",
            "critical_failure": "A heckler joins in, and he's better. You are upstaged in your own karaoke slot.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+M", "stress": "+XS"},
        },
        {
            "label": "Swap songs with a friend",
            "description": "A duet is a shared embarrassment.",
            "critical_success": "The duet is lovely. You harmonise by accident and the pub joins in. It's an actual moment.",
            "success": "You belt it out together, laughing. The crowd cheers for the two of you.",
            "mild_success": "You mostly keep time. Your friend carries the tune and you carry the tambourine.",
            "mild_failure": "Your friend forgets the words. You both mumble 'la la la'.",
            "failure": "The duet falls apart in the second verse. You each blame the other.",
            "critical_failure": "You pick the wrong song and it's a rap. Neither of you knows a rap. The pub holds a minute's silence.",
            "checks": {"social": 1},
            "effects": {"social": "+L", "happiness": "+S"},
        },
        {
            "label": "Slip out of the toilet window",
            "description": "A strategic retreat.",
            "critical_success": "You escape, and next door's chippy gives you free chips for the story. Your friends are impressed at your commitment.",
            "success": "You're out and away, with only a mild scrape. The chips are a comfort.",
            "mild_success": "You get out, though a bin helps. A cat watches from the wall.",
            "mild_failure": "You get stuck with your head out and your feet in. A friend rescues you, laughing.",
            "failure": "The window is too small. You are found stuck, and the room cheers.",
            "critical_failure": "You wedge in, the staff call the fire brigade and the whole pub watches you being freed to a drum roll.",
            "checks": {"fitness": 1},
            "effects": {"stress": "-S", "social": "-S"},
        },
        {
            "label": "Juggle through the instrumental",
            "description": "Cover the hard bit with beer mats.",
            "critical_success": "Five beer mats and a key change at once. The pub gives you a standing ovation and a bar tab.",
            "success": "Nobody notices the high note because of the beer mats. Triumph.",
            "mild_success": "You drop one, pick it up on the beat and get a cheer.",
            "mild_failure": "You can juggle or sing. The room watches you find this out.",
            "failure": "A beer mat takes out somebody's pint on the big note.",
            "critical_failure": "You juggle the microphone by mistake. The landlord wants a word.",
            "effects": {"social": "+L", "happiness": "+M"},
            "conditions": {"experiences": ["juggling"]},
            "checks": {"fitness": 1},
            "failure_effects": {"social": "-S"},
        },
    ],
}
