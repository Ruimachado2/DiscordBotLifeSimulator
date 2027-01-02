# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   faction_frogs_collect [factions/frogs_collect.py]: sit_down_and_listen on a win (in 3 to 9 days), if its conditions hold
# --- End of story links ---

# How a human gets to know the frogs.

EVENT = {
    "id": "faction_frog_pond_council",
    "title": "The Pond Is in Session",
    "description": (
        "In the park, a dozen frogs are sitting round the pond in a perfect circle. "
        "One of them, larger than the rest and wearing a tiny crown made of a "
        "bottle top, looks straight at you and croaks three times.\n\n"
        "It feels like you've walked into a meeting."
    ),
    "faction": "frogs",
    "conditions": {"form": "human"},
    "options": [
        {
            "label": "Sit down and listen",
            "description": "Respect the meeting.",
            "critical_success": "You sit in silence for an hour. At the end, the frog king croaks once at you, very warmly. You've been accepted. Frogs nod at you in the street now.",
            "success": "You listen politely. At the end, every frog bows. You don't know what you agreed to, but they seem pleased.",
            "mild_success": "You listen. You understand nothing. A frog gives you a fly as a gift.",
            "mild_failure": "You fidget, and a frog shushes you. You didn't know frogs could shush.",
            "failure": "Your phone rings in the middle of the meeting. The ringtone is a frog. They take it very badly.",
            "critical_failure": "You sit on the frog king's throne (a mossy stone) by mistake. The meeting ends in uproar.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
        {
            "label": "Croak back",
            "description": "Do as the frogs do.",
            "critical_success": "Your croak is perfect. The frogs go wild. You are made an honorary frog, which you didn't know was possible.",
            "success": "Your croak gets a lot of croaks back. You think you've made friends. You definitely made friends.",
            "mild_success": "Your croak is a bit off, but they appreciate the effort.",
            "mild_failure": "You croak something rude in frog. You'll never know what.",
            "failure": "You croak so loudly that a jogger falls into the pond. The frogs blame you.",
            "critical_failure": "Your croak was a declaration of war. You won't find out until later, but you've started something.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+M"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Feed them breadcrumbs",
            "description": "That's what you do at a pond, isn't it?",
            "critical_success": "The frogs are touched. It's not their food, but it's the thought. The frog king lets you keep a bottle top.",
            "success": "The frogs don't eat bread, but the ducks do, and the frogs enjoy watching the ducks fight.",
            "mild_success": "The bread floats. The frogs look at it. Then at you. Then at the bread.",
            "mild_failure": "You throw a crumb and it hits the frog king on the head.",
            "failure": "The ducks arrive, chase the frogs off and then chase you.",
            "critical_failure": "You throw the whole loaf in, still in its bag, and block the pond's drain. The frogs will remember.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"rep": {"frogs": "+1"}},
            "failure_sets": {"rep": {"frogs": "-1"}},
        },
        {
            "label": "Show them the pond's ring",
            "description": "Hold it up where they can all see.",
            "critical_success": "Every frog rises. You are seated at the head of the meeting, and given the bottle-top crown to try on.",
            "success": "Silence, then lots of croaking. You are clearly a friend of the pond.",
            "mild_success": "They admire it and let you sit at the back.",
            "mild_failure": "They think you're handing it back and queue up to take it.",
            "failure": "It slips off into the pond. The meeting stops while you fish for it.",
            "critical_failure": "The one with the crown thinks you're claiming his job.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
            },
            "failure_effects": {
                "happiness": "-S",
            },
            "conditions": {
                "flags": [
                    "item_frog_ring",
                ],
            },
            "sets": {
                "rep": {
                    "frogs": "+2",
                },
            },
        },
    ],
}
