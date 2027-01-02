# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   hair_hood_dryer [hairdressers/hood_dryer.py]: duck_out_early on a win (in 2 to 8 days)
# --- End of story links ---

# Follows hair_hood_dryer, when "duck_out_early" went well.

EVENT = {
    "id": "after_hair_hood_dryer",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "hair_hood_dryer",
        "option": "duck_out_early",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "adult",
        "senior",
    ],
    "title": "Still Tuned In",
    "description": "You left early from under that big dryer, just as it was humming like a faraway radio station. Days later, you catch yourself **humming its advert song**. It isn't one you've ever heard.",
    "options": [
        {
            "label": "Write the tune down",
            "description": "Catch it before it goes",
            "critical_success": "The tune is so catchy that Puddle FM buys it for their weather bulletin.",
            "success": "You get it all down and feel lighter for it.",
            "mild_success": "You catch most of it. The last bar gets away.",
            "mild_failure": "What you've written sounds like a kettle.",
            "failure": "It changes every time you look at the page.",
            "critical_failure": "You hum it at the library and are presented with a very firm card.",
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Go back and listen again",
            "description": "Book another visit",
            "critical_success": "You sit under the dryer for an hour of lovely music and leave with the best hair of your life.",
            "success": "A nice hairstyle and a calming hum. The tune leaves you in peace.",
            "mild_success": "Nothing but static, but your hair looks good.",
            "mild_failure": "Today it's only the weather news for ships, from a place with no sea.",
            "failure": "The dryer is silent and the stylist charges you anyway.",
            "critical_failure": "You nod off and come out with a perm you could store things in.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {
                "success": "-XS",
                "mild_success": "-XS",
                "mild_failure": "-XS",
                "failure": "-S",
                "critical_failure": "-S",
                "critical_success": "-XS",
            },
        },
        {
            "label": "Sing something louder",
            "description": "Drive it out with another song",
            "critical_success": "You sing so well on the high street that people throw coins.",
            "success": "A loud, happy song, and the tune is gone.",
            "mild_success": "It works until bedtime.",
            "mild_failure": "Now you're humming both at once.",
            "failure": "The man at the bus stop joins in, with the jingle, though you never hummed it to him.",
            "critical_failure": "Your neighbours bang on the wall, then find themselves humming it too.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+XS"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
    ],
}
