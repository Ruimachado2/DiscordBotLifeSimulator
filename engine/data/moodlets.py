"""
Moodlets: short moods that wear off after a few days, like the Sims'
moodlets. A moodlet is a flag whose name starts with "mood_", so cards
give it like any flag, "sets": {"flags": ["mood_soggy"]}, test it in
conditions, {"flags": ["mood_soggy"]}, and can end it early with
"-mood_soggy". Getting a mood you already have starts its days again.

Each moodlet works like a trait (data/traits.py) while it lasts:

    "mood_name": {
        "name": "Shown to players",
        "emoji": "💧",
        "description": "What it does, in a few words",
        "days": 2,                     # how long it lasts
        "checks": {"social": -1},      # (optional) added to rolls that check these
        "daily": {"stress": 1},        # (optional) every day while it lasts
        "categories": {"frog": 0.5},   # (optional) these events are likelier
    }

Two moods at once can fuse into a third (COMBOS): soggy and electrified
make you short-circuited. Both old moods go, and the new one starts.
"""

from ..types import Moodlet

MOODLETS: dict[str, Moodlet] = {
    "mood_humiliated": {
        "name": "Humiliated",
        "emoji": "😳",
        "description": "Everyone saw. Everyone",
        "days": 3,
        "checks": {"social": -1},
        "daily": {"stress": 1},
    },
    "mood_smells_of_fish": {
        "name": "Smells of fish",
        "emoji": "🐟",
        "description": "Cats follow you. People don't",
        "days": 2,
        "checks": {"social": -2},
        "categories": {"pets_and_animals": 1, "dating_disasters": 0.5},
    },
    "mood_soggy": {
        "name": "Soggy",
        "emoji": "💧",
        "description": "Damp in places that shouldn't be damp",
        "days": 2,
        "checks": {"happiness": -1},
    },
    "mood_electrified": {
        "name": "Electrified",
        "emoji": "⚡",
        "description": "Hair on end, thoughts at the speed of light",
        "days": 2,
        "checks": {"intelligence": 1, "health": -1},
        "categories": {"inventions": 1},
    },
    "mood_short_circuited": {
        "name": "Short-circuited",
        "emoji": "🔌",
        "description": "Soggy and electrified at once. You can hear the Wi-Fi",
        "days": 3,
        "checks": {"intelligence": -2},
        "daily": {"health": -2},
        "categories": {"inventions": 1, "sentient_toaster": 1},
    },
    "mood_hungover": {
        "name": "Hungover",
        "emoji": "🥴",
        "description": "Light is the enemy",
        "days": 1,
        "checks": {"intelligence": -2, "health": -1},
    },
    "mood_smug": {
        "name": "Smug",
        "emoji": "😏",
        "description": "Unbearably pleased with yourself",
        "days": 3,
        "checks": {"happiness": 1, "social": -1},
    },
    "mood_inspired": {
        "name": "Inspired",
        "emoji": "💡",
        "description": "Ideas everywhere, some of them good",
        "days": 3,
        "checks": {"intelligence": 2},
        "categories": {"inventions": 0.5},
    },
    "mood_heartbroken": {
        "name": "Heartbroken",
        "emoji": "💔",
        "description": "Sad songs hit different",
        "days": 4,
        "checks": {"social": -1},
        "daily": {"happiness": -2},
    },
    "mood_in_love": {
        "name": "In love",
        "emoji": "😍",
        "description": "Floating slightly above the pavement",
        "days": 3,
        "checks": {"social": 1},
        "daily": {"happiness": 1, "stress": -1},
    },
    "mood_pumped": {
        "name": "Pumped",
        "emoji": "💪",
        "description": "Could fight a goose. Might",
        "days": 2,
        "checks": {"health": 1},
        "categories": {"sports_and_competitions": 0.5},
    },
    "mood_paranoid": {
        "name": "Paranoid",
        "emoji": "👀",
        "description": "Something is watching. Probably",
        "days": 3,
        "checks": {"stress": -1},
        "daily": {"stress": 1},
        "categories": {"supernatural": 0.5, "alien_abduction": 0.5},
    },
    "mood_viral": {
        "name": "Going viral",
        "emoji": "📱",
        "description": "Your phone hasn't stopped buzzing",
        "days": 3,
        "checks": {"social": 2},
        "categories": {"internet_fame": 1, "celebrity_encounters": 0.5},
    },
    "mood_golden": {
        "name": "Golden",
        "emoji": "🌟",
        "description": "Warm, glowing and fond of everyone",
        "days": 3,
        "checks": {"happiness": 1, "social": 1},
    },
    "mood_wired": {
        "name": "Wired",
        "emoji": "☕",
        "description": "Can hear colours. Can't sit down",
        "days": 2,
        "checks": {"intelligence": 1, "health": -1},
        "daily": {"stress": 2},
    },
    # Moods that only come from two others fusing (see COMBOS).
    "mood_meme": {
        "name": "Living meme",
        "emoji": "🤡",
        "description": "Your worst moment, now with a caption",
        "days": 4,
        "checks": {"social": 1},
        "daily": {"stress": 1},
        "categories": {"internet_fame": 1},
    },
    "mood_mad_genius": {
        "name": "Mad genius",
        "emoji": "🧪",
        "description": "Hungover and inspired: the dangerous kind of clever",
        "days": 2,
        "checks": {"intelligence": 3, "health": -1},
        "categories": {"inventions": 1, "time_travel": 1},
    },
    "mood_insufferable": {
        "name": "Insufferable",
        "emoji": "🦚",
        "description": "Pumped and smug. Talks about protein a lot",
        "days": 3,
        "checks": {"health": 2, "social": -2},
    },
    "mood_sad_karaoke": {
        "name": "Sad karaoke",
        "emoji": "🎤",
        "description": "Heartbroken and hungover: ballads at 3am",
        "days": 2,
        "checks": {"social": -1},
        "daily": {"stress": -2, "happiness": -1},
    },
}

# Two moods at once fuse into a third, as (mood, mood): (result, what
# happens). The result can be any moodlet, even an ordinary one.
COMBOS: dict[tuple[str, str], tuple[str, str]] = {
    ("mood_soggy", "mood_electrified"): (
        "mood_short_circuited",
        "Being soggy and electrified at the same time goes about as well as you'd expect",
    ),
    ("mood_humiliated", "mood_viral"): (
        "mood_meme",
        "The internet found the embarrassing bit",
    ),
    ("mood_hungover", "mood_inspired"): (
        "mood_mad_genius",
        "A pounding head and a brilliant idea: nothing good can come of this",
    ),
    ("mood_pumped", "mood_smug"): (
        "mood_insufferable",
        "All that confidence has nowhere to go",
    ),
    ("mood_heartbroken", "mood_hungover"): (
        "mood_sad_karaoke",
        "Somebody handed you a microphone",
    ),
    ("mood_smells_of_fish", "mood_in_love"): (
        "mood_heartbroken",
        "Love, it turns out, does not conquer the smell of fish",
    ),
}
