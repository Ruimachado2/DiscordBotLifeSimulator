# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   house_damp_builder [house/house_damp_builder.py]: any option on a loss (in 2 days), if its conditions hold
# --- End of story links ---

# The start of the damp problem.

EVENT = {
    "id": "house_damp",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "conditions": {
        "flags": [
            "home_owner",
            "-disaster_damp",
        ],
    },
    "title": "The Damp Patch",
    "description": "There's a damp patch on your wall. It's the size of a saucer, and it looks a bit like {mayor}.",
    "options": [
        {
            "label": "Paint over it",
            "description": "Out of sight.",
            "critical_success": "Gone, and the colour is so nice you do the whole room.",
            "success": "Gone. A lovely clean wall.",
            "mild_success": "Three coats later it's only a faint shadow.",
            "mild_failure": "It comes back by teatime.",
            "failure": "The mayor's face comes back through the paint, frowning.",
            "critical_failure": "The paint slides off in one sheet. The patch underneath has doubled.",
            "effects": {
                "money": "-XS",
                "happiness": "+S",
            },
            "failure_sets": {
                "flags": [
                    "disaster_damp",
                ],
            },
            "failure_followup": {
                "event": "house_damp_builder",
                "in_days": 2,
            },
        },
        {
            "label": "Call someone in to look",
            "description": "Do it properly, early.",
            "critical_success": "A tiny leak, and behind it a tin of old coins.",
            "success": "A tiny leak, found and fixed.",
            "mild_success": "A leaking pipe, mended with a lot of muttering.",
            "mild_failure": "He can't come until it's worse. So it gets worse.",
            "failure": "He says 'ooh' and leaves. The patch spreads.",
            "critical_failure": "He knocks a hole to see, and finds much, much more.",
            "effects": {
                "money": "-M",
                "stress": "-S",
            },
            "money_gained": {
                "critical_success": "+L",
            },
            "failure_sets": {
                "flags": [
                    "disaster_damp",
                ],
            },
            "failure_followup": {
                "event": "house_damp_builder",
                "in_days": 2,
            },
        },
        {
            "label": "Charge people to see the mayor",
            "description": "It really is very like him.",
            "critical_success": "The local paper comes. You make a fortune, and it dries into a flawless portrait.",
            "success": "A good week's takings before it fades.",
            "mild_success": "A small queue, a small profit, and then it dries out.",
            "mild_failure": "One visitor pays in buttons. The patch has started a second chin.",
            "failure": "Nobody pays. Several people stay for tea. The patch grows.",
            "critical_failure": "{mayor} comes, is offended and sends the council round. The patch grows out of spite.",
            "effects": {
                "social": "+S",
            },
            "checks": {
                "social": 1,
            },
            "money_gained": {
                "mild_success": "+XS",
                "success": "+M",
                "critical_success": "+L",
            },
            "standing": {
                "critical_failure": {
                    "council": "-1",
                },
            },
            "failure_sets": {
                "flags": [
                    "disaster_damp",
                ],
            },
            "failure_followup": {
                "event": "house_damp_builder",
                "in_days": 2,
            },
        },
    ],
}
