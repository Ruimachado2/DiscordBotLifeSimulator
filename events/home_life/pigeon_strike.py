# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   home_pigeon_union [home_life/pigeon_union.py]: join_the_union on a win (in 4 to 9 days)
# --- End of story links ---

# Comrades called to the picket line, after joining the pigeons' union.

EVENT = {
    "id": "home_pigeon_strike",
    "title": "Comrade, We Need You",
    "after": {
        "event": "home_pigeon_union",
        "option": "join_the_union",
        "outcome": "win",
        "in_days": [
            4,
            9,
        ],
    },
    "description": "There's a tap at the window. It's Derek the shop steward, wearing a tiny armband. The bakery on the high street has started putting lids on its bins. 'Comrade,' he says. 'You signed the card. We march at noon.'",
    "options": [
        {
            "label": "March with the pigeons",
            "description": "You signed the card.",
            "critical_failure": "The march turns into a flock and the flock turns on you. You walk home covered in bird mess.",
            "critical_failure_effects": {"happiness": -25},
            "failure": "You are the only one who can't fly over the police tape. You're moved along, loudly.",
            "mild_failure": "You march alone for the first half. The pigeons had stopped for chips.",
            "mild_success": "A small, dignified march. The bakery agrees to one lid off on Sundays.",
            "success": "The lids come off. Derek gives a speech about you from on top of a bollard.",
            "critical_success": "Total victory. A crumb dividend is declared and someone pays you in coins found under benches.",
            "checks": {
                "social": 1,
                "fitness": 1,
            },
            "effects": {
                "social": "+M",
                "happiness": "+M",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Negotiate with the baker yourself",
            "description": "One big pink human to another.",
            "critical_failure": "The baker bans you, your pigeons and anyone who looks like they might know a pigeon.",
            "failure": "The baker laughs so much that Derek takes it out on your windowsill.",
            "mild_failure": "The baker offers a single crust. Derek takes it as an insult, mostly to you.",
            "mild_success": "You get the lids off one bin. Derek calls it 'a start' in an unhappy voice.",
            "success": "You strike a deal over a cup of tea. The baker throws in a loaf for you.",
            "critical_success": "The baker is so moved that he hires you to write his window signs, and feeds the whole union.",
            "checks": {
                "intelligence": 1,
                "social": 1,
            },
            "effects": {
                "intelligence": "+S",
                "money": "+S",
            },
            "failure_effects": {
                "stress": "+S",
            },
        },
        {
            "label": "Say your union card has lapsed",
            "description": "Cowardly, but dry.",
            "critical_failure": "Derek holds a vote. Everyone agrees you are a traitor to the workers, and the whole flock takes revenge on your washing.",
            "failure": "Derek checks his clipboard. It has not lapsed. There are consequences, mainly on your windows.",
            "mild_failure": "Derek looks at you for a very long time, with one eye, then the other.",
            "mild_success": "He accepts it, sadly, and stamps something. You keep your Saturday.",
            "success": "Derek says there are no hard feelings and leaves you a feather as a keepsake.",
            "critical_success": "Turns out lapsed members get a pension. Yours is a small pile of coins in the gutter every Friday.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "stress": "-M",
                "money": "+XS",
            },
            "failure_effects": {
                "stress": "+S",
                "happiness": "-S",
            },
        },
    ],
    "once": True,
}
