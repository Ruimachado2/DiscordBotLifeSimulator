"""
Voices in their head (engine/voices.py): a stat or a side of the
personality butts in under a poll.

Each speaker has:
    name, emoji
    when    card conditions for them to speak
    kind    "chatter"  just opinions
            "reads"    notices something true about the options
            "blusters" confidently names an option for no good reason
    lines   what they say. "reads" lines use {best} (the best odds) or
            {deadly} (a deadly option); "blusters" lines use {random}.

A speaker is always the same kind, so the channel can learn who to
trust.
"""

from typing import Any

VOICE_CHANCE = 0.4

VOICES: dict[str, dict[str, Any]] = {
    "academics": {
        "name": "Academics",
        "emoji": "🎓",
        "kind": "reads",
        "when": {"academics": {"min": 65}},
        "lines": [
            "I have read the small print. “{best}” has the best odds, and I checked twice.",
            "Statistically, and I do mean statistically, “{best}”.",
            "There is a footnote here about “{deadly}”. The footnote is a skull.",
        ],
    },
    "intelligence": {
        "name": "Wits",
        "emoji": "🧠",
        "kind": "reads",
        "when": {"intelligence": {"min": 65}},
        "lines": [
            "Quietly now: “{best}” is the one most likely to work.",
            "People get hurt doing things like “{deadly}”. I'm only saying.",
            "I've done the sums on a napkin. “{best}”.",
        ],
    },
    "fitness": {
        "name": "Fitness",
        "emoji": "💪",
        "kind": "blusters",
        "when": {"fitness": {"min": 70}},
        "lines": [
            "“{random}”. With the legs. Trust the legs.",
            "You could take that goose. There is no goose. Do “{random}” anyway.",
            "I vote we do “{random}” and then a lap.",
        ],
    },
    "stress": {
        "name": "Stress",
        "emoji": "😰",
        "kind": "blusters",
        "when": {"stress": {"min": 60}},
        "lines": [
            "“{random}”. Now. Before anyone thinks about it.",
            "Everyone is looking. Everyone. Do “{random}”.",
            "If it's not “{random}” we are doomed. We may be doomed anyway.",
        ],
    },
    "gloom": {
        "name": "The grey voice",
        "emoji": "🌧️",
        "kind": "chatter",
        "when": {"gloom": {"min": 4}},
        "lines": [
            "Does it matter which?",
            "You could stay in bed. Nobody would mind. That's the trouble.",
            "It went badly last time. Which time? Any time.",
        ],
    },
    "cheer": {
        "name": "Good mood",
        "emoji": "🌞",
        "kind": "blusters",
        "when": {"happiness": {"min": 75}},
        "lines": [
            "“{random}”! What's the worst that could happen?",
            "I've a lovely feeling about “{random}”. I have it about most things.",
            "Do “{random}”, and afterwards there'll probably be cake.",
        ],
    },
    "empty_pockets": {
        "name": "Empty pockets",
        "emoji": "💸",
        "kind": "chatter",
        "when": {"money": {"max": 0}},
        "lines": [
            "Whatever it is, we are not paying for it.",
            "Has anyone checked down the back of the sofa?",
            "I can offer one button and a bus ticket from last spring.",
        ],
    },
    "social": {
        "name": "The gossip",
        "emoji": "👥",
        "kind": "chatter",
        "when": {"social": {"min": 70}},
        "lines": [
            "Whatever you do, do it where the neighbours can see.",
            "I'm telling at least four people about this.",
            "Somebody at the shop will have an opinion. Somebody always does.",
        ],
    },
    "daring": {
        "name": "Daring",
        "emoji": "🎢",
        "kind": "chatter",
        "when": {"personality": {"daring": {"min": 1}}},
        "lines": [
            "Pick the one that makes your stomach drop.",
            "Sensible is just scared wearing a cardigan.",
        ],
    },
    "cautious": {
        "name": "Caution",
        "emoji": "🧣",
        "kind": "reads",
        "when": {"personality": {"daring": {"max": -1}}},
        "lines": [
            "“{best}” is the safest, and safe is a lovely thing to be.",
            "Anything but “{deadly}”. Please.",
        ],
    },
    "curious": {
        "name": "Curiosity",
        "emoji": "🔎",
        "kind": "chatter",
        "when": {"personality": {"curious": {"min": 1}}},
        "lines": [
            "Yes, but what's behind it?",
            "I don't care which we pick, as long as we find out why.",
        ],
    },
    "spender": {
        "name": "The wallet's enemy",
        "emoji": "🛍️",
        "kind": "chatter",
        "when": {"personality": {"spender": {"min": 1}}},
        "lines": [
            "Is there an option with a gift shop?",
            "Money is only paper that hasn't had any fun yet.",
        ],
    },
}
