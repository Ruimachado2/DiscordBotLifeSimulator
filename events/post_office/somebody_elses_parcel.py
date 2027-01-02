# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   post_mr_flitch_calls [post_office/mr_flitch_calls.py]: keep_it_safe (in 2 to 5 days)
# --- End of story links ---

# A Parcel for Somebody Else

EVENT = {
    "id": "post_somebody_elses_parcel",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "A Parcel for Somebody Else",
    "description": "A large parcel has arrived addressed to a Mr Q. Flitch, at your address. It is warm, and it says THIS WAY UP on every side.",
    "options": [
        {
            "label": "Keep it safe for him",
            "description": "Put it somewhere sensible and leave a note at the post office.",
            "critical_success": "You guard it like a crown jewel, and the postmistress is so impressed that she puts you on the Trusted Parcel list.",
            "success": "You keep it dry, warm and the right way up, as far as that's possible.",
            "mild_success": "It's safe, though you did have to guess which way was up.",
            "mild_failure": "It ticks. Not loudly. Just enough.",
            "failure": "You sit on it by mistake and something inside says 'Well, really.'",
            "critical_failure": "You put it by the radiator and it swells until it takes the door off its hinges.",
            "key": "keep_it_safe",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "happiness": "+S",
                "social": "+XS",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "post_mr_flitch_calls",
                            },
                        ],
                    },
                    "success": "Mr Flitch again. You know the drill: dry, warm, right way up.",
                    "failure": "You've done this before and got careless. You sit on it and something inside says, 'Really? Again?'",
                },
            ],
        },
        {
            "label": "Peek inside",
            "description": "Just a corner. Just to check.",
            "critical_success": "It's full of tinned peaches and a note saying 'for whoever's curious'. There's money under the bottom tin.",
            "success": "It's knitted clothes for something with three necks. You tape it up and nobody ever knows.",
            "mild_success": "You glimpse straw and lose your nerve.",
            "mild_failure": "The tape won't stick again, and it looks very guilty.",
            "failure": "Something inside peeks back.",
            "critical_failure": "It bursts. Your hallway is ankle deep in wet sawdust and you have to replace the rug.",
            "difficulty": "hard",
            "effects": {
                "happiness": "+M",
                "intelligence": "+XS",
            },
            "failure_effects": {
                "stress": 20,
            },
            "money_gained": {
                "critical_success": "+M",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Send it straight back",
            "description": "Not your problem.",
            "critical_success": "The sender is so relieved that they post you a reward and a very nice tin of shortbread.",
            "success": "You drop it at the counter and walk out free.",
            "mild_success": "They take it, after three forms.",
            "mild_failure": "You have to pay the postage yourself.",
            "failure": "It comes back the next morning, slightly bigger.",
            "critical_failure": "It comes back with friends. There are now five parcels and they're all warm.",
            "effects": {
                "stress": "-XS",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "mild_failure": "-XS",
            },
        },
    ],
}
