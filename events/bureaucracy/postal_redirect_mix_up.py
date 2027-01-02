# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   admin_dennis_comes_to_stay [bureaucracy/dennis_comes_to_stay.py]: write_back_to_dennis, let_dennis_have_it on a win (in 5 to 12 days)
# --- End of story links ---

# The Postal Redirect

EVENT = {
    "id": "admin_postal_redirect_mix_up",
    "once": True,
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Postal Redirect",
    "description": (
        "A confirmation letter arrives saying all your post is now being sent to a Mr Dennis Pocock "
        "of Hull. You have not moved. You have not met a Dennis. The letter wishes you 'every joy in your new home'.\n\n"
        "A second letter, from Dennis, says he has been enjoying your catalogues."
    ),
    "options": [
        {
            "label": "Write back to Dennis",
            "description": "He seems nice. Be civil.",
            "critical_success": "Dennis forwards everything at once and sends a fruit cake, which is excellent, and you agree to be pen pals.",
            "success": "Dennis sends your post back with a short, warm note about the weather in Hull.",
            "mild_success": "Dennis returns most of it, but keeps a garden catalogue he says 'spoke to him'.",
            "mild_failure": "Dennis writes back at great length about his boiler. You do not get your post.",
            "failure": "Dennis has opened your bank statement 'to check it was yours' and has opinions about your spending.",
            "critical_failure": "Dennis has already ordered a hat in your name. It is on its way and it is not a good hat.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+S", "money": "+S"},
        },
        {
            "label": "Phone the post office",
            "description": "Wait on hold with a firm tone.",
            "critical_success": "A tired but brilliant clerk fixes everything in four minutes and apologises twice.",
            "success": "After forty minutes of hold music the redirect is undone and a form is promised.",
            "mild_success": "They cancel the redirect but not Dennis's right to your Tuesday post.",
            "mild_failure": "They put the redirect on Dennis's side too, so now you get his post and he gets yours.",
            "failure": "You are cut off at minute fifty-two and have to start again.",
            "critical_failure": "The hold music is so bad that you begin to hum it. You hum it for days.",
            "checks": {"intelligence": 1, "stress": 1},
            "effects": {"stress": "+S", "happiness": "-S"},
        },
        {
            "label": "Go to Hull and get it yourself",
            "description": "A day trip, because you're annoyed.",
            "critical_success": "You find Dennis, collect your post and a free sandwich, and see the Humber on a sunny day.",
            "success": "A pleasant day out, a stack of post collected, and a nice pasty from a bakery.",
            "mild_success": "Dennis is out, so you leave with a neighbour's parcel and a mild sense of purpose.",
            "mild_failure": "Dennis has moved, and nobody on the street will say where.",
            "failure": "The train is cancelled, the replacement is late, and Dennis is not in.",
            "critical_failure": "You find the house, but it is a different Dennis, and he is not pleased.",
            "checks": {"fitness": 1, "social": 1},
            "effects": {"fitness": "+S", "money": "-S"},
        },
        {
            "label": "Let Dennis have it",
            "description": "Post is mostly bills anyway.",
            "critical_success": "It turns out your post was nearly all bills. Dennis, very confused, helpfully pays two of them.",
            "success": "The quiet is lovely. No junk mail, no leaflets, and not one reminder.",
            "mild_success": "The post stops. So do the final reminders, for now.",
            "mild_failure": "A last warning to pay does not stop, because it was brought to your door by a very stern man.",
            "failure": "A fine arrives anyway, in a different envelope, from a different office.",
            "critical_failure": "Dennis forwards a bill and an invoice to you in one envelope, marked 'owing', in your own handwriting.",
            "checks": {"stress": 1, "money": 1},
            "effects": {"stress": "-S", "money": "-S"},
            "money_gained": {"critical_success": "+XS"},
        },
        {
            "label": "Look Dennis up",
            "key": "member_look_dennis_up",
            "description": "Somebody at work must have a Dennis on file.",
            "critical_success": "You find the typing error that made Dennis, fix it, and Dennis sends a hamper for freeing him from your catalogues.",
            "success": "Two clicks and the redirect's gone. Your post comes home.",
            "mild_success": "You cancel it, though one gas bill has already gone to Hull.",
            "mild_failure": "There are forty Dennis Pococks. You write to the wrong one.",
            "failure": "You're not supposed to look up members of the public. Someone frowns at you.",
            "critical_failure": "You redirect the whole council's post to Dennis. He is reading it now.",
            "conditions": {
                "flags": ["member_council"],
            },
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+S",
                "stress": "-M",
            },
            "failure_effects": {
                "stress": "+M",
            },
        },
    ],
}
