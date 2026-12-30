# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_cast_ex_neighbour_party [cast/after_cast_ex_neighbour_party.py]: put_a_pillow_over_your_head on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Living next door to the ex: the party with your song on.

EVENT = {
    "id": "cast_ex_neighbour_party",
    "faction": "neighbours",
    "title": "Your Song, Through the Wall",
    "description": (
        "{ex}, next door, is having a party. They are playing the song that used to be "
        "'your song'. For the fourth time.\n\n"
        "Somebody is doing your old dance. Badly."
    ),
    "conditions": {"cast": {"ex": "met"}, "flags": ["ex_neighbour"]},
    "weight": 6,
    "options": [
        {
            "label": "Go round and join in",
            "description": "If you can't beat them, dance.",
            "critical_success": "You do the dance properly and bring the house down. At the end of the night you and {ex} agree that it's all water under the bridge, and mean it.",
            "success": "You have a surprisingly lovely evening. {ex} says it's good to see you happy.",
            "mild_success": "You stay for one drink and leave before the song comes round again.",
            "mild_failure": "Everyone there has heard {ex}'s side of the story.",
            "failure": "You end up crying into a bowl of crisps during the fifth play.",
            "critical_failure": "You grab the speaker to change the song and take the whole table with it.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"happiness": "-M"},
            "sets": {"cast": {"ex": "+1"}},
            "failure_sets": {"cast": {"ex": "-1"}},
            "critical_success_sets": {"flags": ["-ex_neighbour"], "cast": {"ex": "+2"}},
        },
        {
            "label": "Ask them for some new rules",
            "description": "No 'our song'. No exceptions.",
            "critical_success": "{ex} turns it off at once and admits it's been a strange few weeks. You agree to be the sort of neighbours who just nod. Peace at last.",
            "success": "{ex} agrees: that song is retired and neither of you mentions the past. It holds.",
            "mild_success": "They turn it down, and you agree to leave each other be.",
            "mild_failure": "{ex} says it's their song now. They got it in the split.",
            "failure": "{ex} turns it up and dedicates the next play to you.",
            "critical_failure": "The guests boo you all the way back down the path, in time to the music.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-L"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["-ex_neighbour"]},
            "failure_sets": {"cast": {"ex": "-1"}},
        },
        {
            "label": "Play something louder",
            "description": "You have speakers too.",
            "critical_success": "Your playlist is so good that the whole party climbs over the fence to your side. {ex} is left alone with 'your song'.",
            "success": "You drown them out completely. Victory has a very strong bass line.",
            "mild_success": "It's a draw. The street has never been so loud.",
            "mild_failure": "Your speaker is about as loud as a polite cough.",
            "failure": "Your shuffle lands on 'your song' too. {ex} takes it as a message.",
            "critical_failure": "The police arrive, and somehow it's only your door they knock on.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"cast": {"ex": "-1"}},
            "failure_sets": {"cast": {"ex": "-1"}},
        },
        {
            "label": "Put a pillow over your head",
            "description": "It'll end eventually.",
            "critical_success": "You sleep like a baby and wake to a note from {ex} apologising for the noise.",
            "success": "You drop off somewhere around the sixth play.",
            "mild_success": "You get a bit of sleep, though you dream in that tune.",
            "mild_failure": "You know every word, and you sing them into the pillow.",
            "failure": "It goes on until four. You are awake for all of it.",
            "critical_failure": "You doze off and ring {ex} in your sleep to say you miss the dancing.",
            "checks": {"health": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "health": "-S"},
        },
    ],
}
