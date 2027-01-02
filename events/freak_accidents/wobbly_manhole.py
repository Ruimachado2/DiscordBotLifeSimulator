# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_freak_wobbly_manhole [freak_accidents/after_freak_wobbly_manhole.py]: keep_spinning_and_make_it_a_dance on a loss (in 2 to 8 days)
#   after_freak_wobbly_manhole_well [freak_accidents/after_freak_wobbly_manhole_well.py]: keep_spinning_and_make_it_a_dance on a win (in 2 to 8 days)
# --- End of story links ---

# A manhole cover that has started to spin when stepped on.

EVENT = {
    "id": "freak_wobbly_manhole",
    "title": "The Manhole Cover Wobbles",
    "description": (
        "There's a manhole cover on the high street that has started to spin like a coin when stepped on. {name} has stepped on it. It's spinning. You're on it. From below, something in the sewer lets out a slow, deep sigh.\n\nA small crowd gathers. Someone puts on music."
    ),
    "options": [
        {
            "label": "Leap off it",
            "description": "Jump clear while it's still spinning.",
            "critical_success": "You spring off like a ballet dancer and land in a perfect ballet pose. Huge applause.",
            "success": "You hop clear and the cover clangs flat. A tiny bow and you're on your way.",
            "mild_success": "You stumble clear with a twisted ankle. Not bad.",
            "mild_failure": "You leap, the cover tips and you go in up to your waist.",
            "failure": "The cover flips and you drop into the sewer. It's dark, wet and smells of everything.",
            "critical_failure": "You drop into the sewer and are swept two streets along, past the river and out to sea. The manhole cover settles back with a satisfied clunk.",
            "deadly": "Dropped down a wobbly manhole on the way to the sea",
            "checks": {"fitness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": -25, "happiness": "-S"},
        },
        {
            "label": "Keep spinning and make it a dance",
            "description": "You're spinning anyway. Go for it.",
            "critical_success": "You dance on the spinning cover for an hour. The crowd throws money. A video of you spreads all over the internet.",
            "success": "Your manhole dance draws a crowd and a hat full of coins.",
            "mild_success": "A few people clap. You're very dizzy.",
            "mild_failure": "You spin off and into a bollard.",
            "failure": "You spin off, into the bollard, then into a bin, then into the road.",
            "critical_failure": "You spin so fast you drill yourself into the sewer.",
            "checks": {"social": 1, "fitness": 1},
            "effects": {"money": "+S", "social": "+M"},
            "failure_effects": {"health": -25},
            "critical_success_sets": {"flags": ["mood_viral"]},
        },
        {
            "label": "Stand perfectly still",
            "description": "Balance it out. Become the centre of the earth.",
            "critical_success": "The cover slows and stops dead. A council worker arrives and thanks you for your service.",
            "success": "You balance and it slows down. You step off very carefully.",
            "mild_success": "It slows down, and you step off a bit green.",
            "mild_failure": "It keeps going. You're sick in a flower bed.",
            "failure": "It tips you off onto the pavement, face first.",
            "critical_failure": "The thing in the sewer reaches up and grabs your shoe. It keeps it.",
            "checks": {"stress": -1, "intelligence": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"health": -15, "happiness": "-S"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"critical_success": {"council": "+1"}},
        },
        {
            "label": "Report it to the council",
            "description": "From a safe distance, after stepping off.",
            "critical_success": "The council fixes it the same day and gives you a little badge for civic duty.",
            "success": "The council says it'll be fixed in six to eight weeks. Progress.",
            "mild_success": "The council sends a form. You fill it in. You feel useful.",
            "mild_failure": "The council says it is meant to do that.",
            "failure": "The council fines you for stepping on it without a permit.",
            "critical_failure": "The council puts your name on the manhole cover as the person responsible.",
            "checks": {"intelligence": 1},
            "money_lost": {"failure": "-S"},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "standing": {"critical_failure": {"council": "-1"}, "failure": {"council": "-1"}},
            "sets": {"rep": {"council": "+1"}},
        },
    ],
}
