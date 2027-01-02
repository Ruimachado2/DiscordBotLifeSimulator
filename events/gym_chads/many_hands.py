# --- Story links (written by writer_tools.story_links: don't edit) ---
# Always books:
#   gym_chads_winston_moves_house [gym_chads/gym_chads_winston_moves_house.py]: any option (in 6 to 20 days), if its conditions hold
# --- End of story links ---

# Friendly visit: the gym chads like the character (standing 4+). Gym members only.

EVENT = {
    "id": "gym_chads_many_hands",
    "title": "Many Hands, Light Work",
    "description": (
        "You mention at the gym that you need to move a sofa. By the time you get home, "
        "a small convoy of vans is outside and eleven bodybuilders in matching vests are "
        "lined up on your pavement.\n\n"
        '"Tell us where it goes," says Winston, "and we\'ll tell it it\'s lovely."'
    ),
    "conditions": {"flags": ["item_gym"], "rep": {"gym_chads": {"min": 4}}},
    "weight": 2,
    "options": [
        {
            "label": "Let them carry everything",
            "description": "Wardrobes, sofas, the lot.",
            "critical_success": "They carry your whole house in four minutes, then put it all back better than you had it. A chad hangs your pictures at exactly the right height and says a short prayer over the shelf.",
            "success": "The chads carry the sofa on their shoulders as if a king were sitting on it. Everything is moved by lunch, and nothing has a scratch.",
            "mild_success": "The sofa is moved. It's in the wrong room, but they carry it to the right one without complaint.",
            "mild_failure": "There's some confusion about which sofa. Two are carried away. One of them was a neighbour's.",
            "failure": "A doorway turns out to be narrower than eleven bodybuilders. They gently, thoroughly widen it.",
            "critical_failure": "They lift the whole house a little to get under the sofa. The house is fine, but there are cracks, and a very polite apology.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+M", "fitness": "+XS"},
            "failure_effects": {"money": "-S", "stress": "+S"},
            "standing": {"mild_failure": {"neighbours": "-1"}},
            "sets": {"rep": {"gym_chads": "+1"}},
        },
        {
            "label": "Join in and carry something small",
            "description": "A lamp, or perhaps a cushion.",
            "critical_success": "You carry a cushion with such dignity that the chads give you a standing ovation, then a lamp, then a medal made of foil.",
            "success": "You carry a lamp, a cushion and half a shelf. They say 'great form' about everything you do.",
            "mild_success": "You carry a lamp. A chad carries you carrying a lamp, for morale.",
            "mild_failure": "You pick up a box, the box is heavy, and nine chads rush to carry both of you.",
            "failure": "You drop a box of crockery. The chads freeze, then spend ten minutes consoling the pieces.",
            "critical_failure": "You carry a box labelled FRAGILE. It is labelled that for a reason, and the reason is loud.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "happiness": "+S", "social": "+S"},
            "failure_effects": {"money": "-S"},
        },
        {
            "label": "Make them all tea",
            "description": "The least you can do.",
            "critical_success": "You make eleven perfect cups, and Winston says it's the best tea he's had in his life. He weeps into the saucer.",
            "success": "The chads sit on the pavement with tiny cups, looking like giants at a doll's tea party. It's wonderful.",
            "mild_success": "You run out of mugs and they take turns. Nobody minds.",
            "mild_failure": "The tea is cold by the time you finish. They drink it anyway, bravely, and say 'refreshing'.",
            "failure": "You use salt instead of sugar. They each drink it politely and say 'interesting' in a very small voice.",
            "critical_failure": "The kettle explodes, because eleven bodybuilders and a kettle is too much for any house. They fix it in a heartbeat, with only mild sobbing.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "social": "+S", "money": "-XS"},
            "failure_effects": {"stress": "+S"},
            "sets": {"rep": {"gym_chads": "+1"}},
        },
    ],
}
