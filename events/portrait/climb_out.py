# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   portrait_old_habits [portrait/old_habits.py]: any option except stay_up_there on a win (in 4 to 12 days), if its conditions hold
# --- End of story links ---

# A way out: over the frame and down the wall.

EVENT = {
    "id": "portrait_climb_out",
    "title": "Over the Edge",
    "forms": ["portrait"],
    "weight": 1,
    "weight_grows": 4,
    "description": "It's the one night of the year when the museum's alarm is being mended. The painted duchess tells you so, behind her fan. 'Nobody has got past the bottom of the wall,' she says, 'since the drummer boy.'\n\nYou put a hand to the edge of the picture. It goes through.",
    "options": [
        {
            "label": "Climb down the wall",
            "description": "Frame, picture rail, radiator, floor.",
            "critical_success": "You step down like a king or queen, human from head to foot. The duchess is crying, and that's not even good for her paint.",
            "success": "Rail, radiator, floor. You stand there in the dark, breathing, with a real pulse. The whole gallery is cheering in whispers.",
            "mild_success": "You land in a heap by the radiator, human, though your left hand stays a bit flat until Friday.",
            "mild_failure": "One leg's out and it's a real leg, but it's got pins and needles. You have to take it back in.",
            "failure": "You get to the picture rail and look down. You're a portrait of somebody clinging to a picture rail until morning.",
            "critical_failure": "You fall off the radiator, flat, and slide under it. You're found with a ruler and hung back up, creased.",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+XL"},
            "failure_effects": {"health": -20},
            "difficulty": "hard",
            "sets": {"form": "human"},
        },
        {
            "label": "Borrow a ladder from another painting",
            "description": "There's a painting of farmers in Room Three.",
            "critical_success": "All the farmers come to hold it steady. You step off, human, with an apple in your pocket that was painted in 1782. It's delicious.",
            "success": "They pass it along, frame to frame, right down the corridor. You climb down it and off the end, human.",
            "mild_success": "It's wobbly, and it smells of turnips, but you reach the floor. You're human.",
            "mild_failure": "It's three rungs short, and one of them is a mistake by the artist.",
            "failure": "The farmer wants to know what's in it for him, and he's still asking when the sun comes up.",
            "critical_failure": "The painter didn't get the sizes right. The ladder is as big as a church, and it goes through the ceiling.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"stress": 20},
            "sets": {"form": "human"},
        },
        {
            "label": "Paint yourself a door",
            "description": "There's a brush in the room where paintings are mended, and your arm's quite long tonight.",
            "critical_success": "It's such a good door that the museum keeps it as art. You're human by then, and you go and see it sometimes.",
            "success": "You turn the handle and walk out into the corridor, human, with a dab of green on your nose.",
            "mild_success": "It opens, with a push, into the broom cupboard. You're human, and there's a mop on your head.",
            "mild_failure": "The paint's still wet. You leave a dent in it the shape of you.",
            "failure": "You paint a lovely door. It's locked. You didn't paint a key.",
            "critical_failure": "You paint it very badly, and something else comes out of it. It's a horse, more or less.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"form": "human"},
        },
        {
            "label": "Stay up there",
            "description": "It's warm. It's quiet. You know everyone.",
            "critical_success": "They hold a party for you, for staying. The shipwreck painting sends up a rocket to celebrate.",
            "success": "The duchess squeezes your hand through the frame. She'd never have said so, but she's glad.",
            "mild_success": "You sit on your hill and watch the moon come through the skylight.",
            "mild_failure": "'I'd have gone,' says the lemon in the painting next to you.",
            "failure": "You lie awake thinking about stairs.",
            "critical_failure": "The drummer boy's story comes out. It's not a nice story, and it goes on until dawn.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "difficulty": "easy",
        },
    ],
}
