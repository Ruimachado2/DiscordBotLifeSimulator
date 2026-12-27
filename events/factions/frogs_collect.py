# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   faction_frog_pond_council [factions/frog_pond_council.py]: sit_down_and_listen on a win (in 3 to 9 days)
# --- End of story links ---

# You listened at the pond meeting and apparently agreed to something.

EVENT = {
    "id": "faction_frogs_collect",
    "title": "What You Agreed To",
    "description": "The frog with the bottle-top crown is on your doormat, with two clerks and a lily pad covered in tiny marks. That meeting you sat through so politely: you were volunteering. The frogs have come to collect.",
    "faction": "frogs",
    "conditions": {"form": "human"},
    "once": True,
    "after": {
        "event": "faction_frog_pond_council",
        "option": "sit_down_and_listen",
        "outcome": "win",
        "in_days": [3, 9],
    },
    "options": [
        {
            "label": "Honour it, whatever it is",
            "description": "A promise is a promise.",
            "critical_success": "It was Guardian of the Pond. There is a ceremony, a very small cape and croaking in your honour until dawn.",
            "success": "It was minding the spawn for a weekend. You use the bath. They're pleased.",
            "mild_success": "It was chairing the next meeting. You croak through the minutes.",
            "mild_failure": "It was minding the spawn. All of the spawn. There's no room in the bath for you.",
            "failure": "It was catching supper. You are bad at flies.",
            "critical_failure": "It was a duel with a heron. The heron wins.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"health": 1},
        },
        {
            "label": "Ask to see the small print",
            "description": "Squint at the lily pad.",
            "critical_success": "You find a loophole in slime so elegant that the frogs make you their lawyer, unpaid but adored.",
            "success": "You negotiate it down to looking after the bench by the pond.",
            "mild_success": "You can't read it, but you frown until they shorten it.",
            "mild_failure": "A clerk eats the clause you were relying on.",
            "failure": "The small print says it is binding on your grandchildren.",
            "critical_failure": "You accidentally sign it again.",
            "effects": {"intelligence": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Say you only nodded to be polite",
            "conduct": "honest",
            "description": "Honesty is a risk.",
            "critical_success": "The frog king admits he does the same at most meetings. You part as close friends.",
            "success": "They grumble, take a biscuit as compensation and go.",
            "mild_success": "They go, slowly, looking back.",
            "mild_failure": "The clerks start crying. Do frogs cry?",
            "failure": "The pond takes it as an insult.",
            "critical_failure": "Your shoes are full of spawn for a week.",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
            "checks": {"social": 1},
        },
        {
            "label": "Hold up the pond's ring",
            "description": "Outrank the paperwork.",
            "critical_success": "The whole delegation bows. Not only are you excused, they owe you one.",
            "success": "Ring-bearers are exempt. The clerks apologise for the bother.",
            "mild_success": "They halve the duty, out of respect.",
            "mild_failure": "The king asks to borrow it and you have to wrestle it back.",
            "failure": "They say the ring is exactly why it has to be you.",
            "critical_failure": "It rolls into the drain and you all spend the evening on your knees.",
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+XS"},
            "conditions": {"flags": ["item_frog_ring"]},
        },
    ],
}
