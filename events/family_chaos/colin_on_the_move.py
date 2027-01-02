# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   family_gnome_inheritance [family_chaos/gnome_inheritance.py]: put_colin_in_pride_of_place, give_colin_a_little_ceremony on a win (in 5 to 14 days)
# --- End of story links ---

# Follows the gnome will: Colin has ideas of his own.

EVENT = {
    "id": "family_colin_on_the_move",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "title": "Colin Has Moved",
    "description": "Colin the gnome is not where you left him. He is on the doorstep, facing the door, with his hat pulled low.\n\nGreat-Uncle Harold's note said 'look after Colin'. It has occurred to you that it never said why.",
    "after": [
        {
            "event": "family_gnome_inheritance",
            "option": "put_colin_in_pride_of_place",
            "outcome": "win",
            "in_days": [5, 14],
        },
        {
            "event": "family_gnome_inheritance",
            "option": "give_colin_a_little_ceremony",
            "outcome": "win",
            "in_days": [5, 14],
        },
    ],
    "options": [
        {
            "label": "Bring Colin indoors",
            "description": "He looks cold.",
            "critical_success": "Colin takes the armchair. Since then the house has felt lucky: you find a ten-pound note, your keys and a sock you lost years ago.",
            "success": "Colin settles on the windowsill and stays put. You sleep soundly.",
            "mild_success": "Colin stays indoors, apart from Sundays.",
            "mild_failure": "Colin moves to the bathroom. You now shower with your back to the wall.",
            "failure": "You trip over Colin on the landing at midnight. He is unharmed. You are not.",
            "critical_failure": "Colin lets something in behind him. You don't see what. It has eaten all the biscuits.",
            "checks": {"happiness": 1},
            "money_gained": {"critical_success": 10},
            "effects": {"happiness": "+M", "stress": "-M"},
        },
        {
            "label": "Ask the neighbours if they saw anything",
            "description": "Somebody always has.",
            "critical_success": "A neighbour has footage: Colin being 'walked' home by a very polite fox. The whole street becomes friends over it.",
            "success": "It was a child with a wagon, who thought Colin looked lonely. You agree visiting rights.",
            "mild_success": "Three neighbours give three accounts. You have a lovely long chat anyway.",
            "mild_failure": "A neighbour says gnomes 'don't move if they're looked after' and gives you a long look.",
            "failure": "The neighbours decide you're moving him yourself, for attention.",
            "critical_failure": "A neighbour says Harold used to ask the same question, and won't say any more.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+XS"},
            "standing": {
                "failure": {"neighbours": "-1"},
                "mild_success": {"neighbours": "+1"},
                "critical_success": {"neighbours": "+2"},
            },
        },
        {
            "label": "Stay up and watch him",
            "description": "Flask, blanket, window.",
            "critical_success": "At 3am Colin turns out to be guarding the door from next door's enormous cat. You salute him. He is, you're almost sure, pleased.",
            "success": "You stare until dawn and Colin doesn't move. You call that a win.",
            "mild_success": "You nod off for ten minutes. Colin is now facing slightly left.",
            "mild_failure": "You nod off. When you wake, Colin is wearing your blanket.",
            "failure": "You stay up for three nights. Colin waits longer than you.",
            "critical_failure": "You blink, just once, and Colin is on your lap. You do not sleep again this week.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "stress": "+XS"},
        },
    ],
}
