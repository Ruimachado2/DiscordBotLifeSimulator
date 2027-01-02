# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   rel_morris_troupe [relationships/morris_troupe.py]: cheer_from_the_front_row on a win (in 2 to 8 days)
# --- End of story links ---

# Follows rel_morris_troupe, when "cheer_from_the_front_row" went well.

EVENT = {
    "id": "after_rel_morris_troupe",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "rel_morris_troupe",
        "option": "cheer_from_the_front_row",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "conditions": {"partner": ["dating", "married"]},
    "title": "Official Cheerer",
    "description": "The Bells of Doom haven't forgotten **your cheering from the front row**. A man with burnt eyebrows knocks at midnight and offers you a sash: they need an Official Cheerer for the county final.",
    "options": [
        {
            "label": "Accept the sash",
            "description": "Someone has to shout 'huzzah'.",
            "critical_success": "Your huzzah wins them the cup, and the judges give you a medal of your own.",
            "success": "You cheer superbly and they carry you to the chip shop.",
            "mild_success": "You cheer well until your voice gives out in round three.",
            "mild_failure": "You cheer for the wrong troupe for a whole dance.",
            "failure": "Your sash catches light and they call it enthusiasm.",
            "critical_failure": "You huzzah so hard that a judge's wig comes off, and the troupe is disqualified.",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Ask to dance instead",
            "description": "How hard can flaming sticks be?",
            "critical_success": "You're a natural. They rename a step after you and you keep both eyebrows.",
            "success": "You get through the whole dance and only hit one person.",
            "mild_success": "You manage the stepping, but not yet the sticks.",
            "mild_failure": "You go left while everybody else goes right.",
            "failure": "Your dancing handkerchief catches fire and shoots up like a rocket.",
            "critical_failure": "You lose an eyebrow. They promote you, which means more dancing.",
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Offer to sell them earplugs",
            "description": "There's money in midnight noise.",
            "critical_success": "The whole village buys a pair, and the troupe asks for some too.",
            "success": "You sell out to grateful neighbours.",
            "mild_success": "You sell a few and keep the rest.",
            "mild_failure": "The neighbours want them free.",
            "failure": "The troupe takes it as an insult and practises under your window.",
            "critical_failure": "Your earplugs turn out to be tiny marshmallows. There are refunds.",
            "effects": {"money": "+M"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
            "money_lost": {"critical_failure": "-S"},
            "standing": {
                "critical_success": {"neighbours": "+1"},
                "success": {"neighbours": "+1"},
                "failure": {"neighbours": "-1"},
            },
        },
    ],
}
