# Friendly visit: the frogs like the character.

EVENT = {
    "id": "faction_frog_gift",
    "title": "A Gift from the Pond",
    "description": "You wake up to find twelve frogs sitting on your doorstep in a perfect row. The one in the middle holds a slightly muddy gold ring in its mouth.\n\nThe frogs are grateful. They want you to know.",
    "faction": "frogs",
    "conditions": {"rep": {"frogs": {"min": 4}}},
    "weight": 2,
    "options": [
        {
            "label": "Accept the ring",
            "description": "It would be rude not to.",
            "critical_success": "The ring is real gold and very old. You put it straight on, and the frogs are so moved that they tip a century of wishing-well coins onto your doormat.",
            "success": "It's a lovely ring. It fits perfectly. It smells a bit of pond, but you don't care, and you keep it on. The other eleven frogs each leave a coin from the wishing well.",
            "mild_success": "It's a curtain ring. But it's the thought that counts, the frogs look so proud, and they've all collected coins for you from the wishing well.",
            "mild_failure": "The ring is cursed, mildly. Things are slightly damp for a week.",
            "failure": "The ring belongs to a man in the next street who's very cross about it.",
            "critical_failure": "The ring turns your finger green, then your hand, then your arm. It fades. Slowly.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "money": "+M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["item_frog_ring"]},
        },
        {
            "label": "Ask the frogs for advice",
            "description": "They've been watching the world for a long time.",
            "critical_success": "The frogs croak a single, perfect note. Suddenly, you know exactly what to do about everything.",
            "success": "The frogs' advice is 'sit still and wait'. You try it. It works surprisingly well.",
            "mild_success": "The frogs croak at you for an hour. You feel calmer, but no wiser.",
            "mild_failure": "The frogs' advice is 'eat more flies'. You decide not to.",
            "failure": "The frogs advise you to jump into the pond. You do. They didn't mean it literally.",
            "critical_failure": "The frogs' advice ruins your week. Frogs are very bad at human problems.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "faction_frog_pond_council"}]},
                    "success": "They remember you from the meeting and give you the long answer: 'sit still and wait, colleague'. It works.",
                    "failure": "They remember you from the meeting, and advise the pond. Again. You still take it literally.",
                },
            ],
        },
        {
            "label": "Throw them a pond party",
            "description": "Snacks, music and a paddling pool.",
            "critical_success": "The pond party is legendary. Frogs come from three towns over. You are the frog king's best friend now.",
            "success": "The frogs love it. The croaking goes on until dawn and is somehow beautiful.",
            "mild_success": "A nice little party. A few frogs dance. Well, hop rhythmically.",
            "mild_failure": "Your neighbours complain about the croaking. And the frogs. And you.",
            "failure": "The paddling pool bursts. The frogs think it's the best thing ever. Your lounge does not.",
            "critical_failure": "A heron gatecrashes the party. It's carnage. The frogs blame the host.",
            "critical_success_sets": {"flags": ["best_friend"], "friend_name": "King Ribbit"},
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "critical_success": "The pond party is legendary. Frogs come from three towns over. The frog king calls you a true friend of the pond.",
                }
            ],
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+S", "money": "-S"},
            "failure_effects": {"stress": "+M"},
            "standing": {"mild_failure": {"neighbours": "-1"}},
            "sets": {"rep": {"frogs": "+1"}},
        },
    ],
}
