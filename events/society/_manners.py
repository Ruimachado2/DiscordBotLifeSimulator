"""
Shared by the three meetings of the Order (not a card: files starting with
"_" are skipped). Each option tries one set of manners, by its key in MANNERS
(engine/data/town_stories.py). engine/society.py counts the tuts, so the
failure texts never say how many or what was wrong.
"""

# manners: (label, description, the six texts from best to worst)
TRIES: dict[str, tuple[str, str, list[str]]] = {
    "on_once_right": (
        "Hat on, one knock, right hand",
        "Plain, firm and dressed for outdoors.",
        [
            "The wall becomes a door, the door becomes a hall and forty people raise "
            "forty spoons. Someone has already sewn your name into a cushion.",
            "A pause. A bolt slides. 'At last,' says a voice, 'somebody brought up properly.'",
            "The door opens an inch, then the rest of the way, as if it had needed to think.",
            "A small hatch opens, looks at you and shuts.",
            "Someone sighs. You can hear it being written down.",
            "A trapdoor opens. It isn't for you. It's just very bad timing.",
        ],
    ),
    "on_twice_left": (
        "Hat on, two knocks, left hand",
        "Two for luck, and the spoon does say left.",
        [
            "'Oh, well DONE,' says the whole wall. There's a cake with your face on "
            "it, and it's a good likeness.",
            "You hear forty people let out one breath. The door opens.",
            "'Near enough,' says a voice, and then, 'No, it's exactly right. Come in.'",
            "A curtain moves. There was no curtain before.",
            "They let you stand there a while, so that you can think about it.",
            "Your hat is removed from above, looked at and put back the other way round.",
        ],
    ),
    "on_twice_right": (
        "Hat on, two knocks, right hand",
        "How your gran would have done it.",
        [
            "A gong rings, and somebody weeps with joy. You're carried in on a tea tray.",
            "The door swings open. 'She did teach you, then,' says the voice.",
            "The door sticks. They push, you pull, and you're in.",
            "A spyhole opens. The eye in it closes, sadly.",
            "You hear a spoon being put back in a drawer.",
            "The door does open, on to a brick wall with a picture of you on it, crossed out.",
        ],
    ),
    "off_once_left": (
        "Hat off, one knock, left hand",
        "Modest, brief and a bit unusual.",
        [
            "The lights go up along a corridor you'd have sworn was a wall. They're "
            "all standing. They've been standing since you left the house.",
            "'There,' says a voice. 'Was that so hard?' The door opens.",
            "You drop the hat, but you drop it nicely. You're in.",
            "There's some whispering, and then a different sort of whispering.",
            "A note comes under the door. It says 'Hm.'",
            "The washing machines all stop at once, with everybody's washing in, and "
            "turn to look at you.",
        ],
    ),
    "off_once_right": (
        "Hat off, one knock, right hand",
        "The way you'd call on a vicar.",
        [
            "Every spoon in the building rings like a bell. They've kept a chair for "
            "you, and it's the good one.",
            "The door opens before your hand's back at your side. 'We'd hoped so,' says the voice.",
            "'Come in, you're letting the mystery out,' says somebody.",
            "The door hums, as if it's about to speak, and then it doesn't.",
            "Somebody says 'Next', and there's nobody behind you.",
            "You knock so correctly for somewhere else that you get a letter from a vicar.",
        ],
    ),
    "off_twice_left": (
        "Hat off, two knocks, left hand",
        "Everything the odd way round.",
        [
            "There's a silence, then a roar. You're lifted on to shoulders, and one "
            "of them belongs to your dentist.",
            "The bolts go back, all nine. 'Odd,' says the voice, warmly. 'Just right.'",
            "The door opens, and hits you, and they're very nice about it.",
            "You hear someone shuffle some cards. It doesn't sound like good news.",
            "A tiny flag comes up through the floor. It's at half mast.",
            "You're handed a leaflet called 'Doors: A Beginner's Guide'.",
        ],
    ),
}


def tries(last_meeting: bool) -> list[dict[str, object]]:
    """The six options of a meeting. The third one shuts the door for good."""

    options: list[dict[str, object]] = []

    for manners, (label, description, texts) in TRIES.items():
        best, good, fair, poor, bad, worst = texts
        option: dict[str, object] = {
            "key": manners,
            "answer": manners,
            "label": label,
            "description": description,
            "critical_success": best,
            "success": good,
            "mild_success": fair,
            "mild_failure": poor,
            "failure": bad,
            "critical_failure": worst,
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["society_member", "-society_invited"]},
        }

        if last_meeting:
            option["failure_sets"] = {"flags": ["society_barred", "-society_invited"]}

        options.append(option)

    return options
