# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   money_get_rich_scheme [money_madness/broke_get_rich_scheme.py]: rent_out_your_shadow on a win (in 4 to 10 days)
# --- End of story links ---

# Follows a good week of renting out your shadow: the shadow has worked out the sums.

EVENT = {
    "id": "money_shadow_wages",
    "title": "Your Shadow Wants to Talk",
    "description": "Since the week you rented your shadow to people sunbathing, it has been standing differently. This morning it is on the kitchen wall with its arms folded, pointing at your wallet.\n\nYou think it has worked out what you owe it.",
    "after": {
        "event": "money_get_rich_scheme",
        "option": "rent_out_your_shadow",
        "outcome": "win",
        "in_days": [4, 10],
    },
    "once": True,
    "options": [
        {
            "label": "Pay it its share",
            "conduct": "kind",
            "description": "It did do all the standing.",
            "critical_success": "Your shadow is so moved that it goes out on weekends by itself and brings the takings home.",
            "success": "You leave half the money on the floor in the sun. By evening it's gone, and your shadow is back where it belongs.",
            "mild_success": "It takes the money and follows you again, a polite half step behind.",
            "mild_failure": "It takes the money and then wants holiday pay.",
            "failure": "You cannot agree on an amount. It does only the very least it must, and only turns up at noon.",
            "critical_failure": "It takes your whole wallet and spends the day at the seaside without you.",
            "checks": {"social": 1},
            "effects": {"money": "-S", "happiness": "+M", "stress": "-M"},
            "money_lost": {"critical_failure": "-M"},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Offer it a partnership",
            "description": "Half each: it does the shade, you do the paperwork.",
            "critical_success": "Your business, You & Shadow, is fully booked all summer. Your shadow does the bills, silently and perfectly.",
            "success": "It shakes your hand to agree. You do the talking, it does the shade, and the money is very welcome.",
            "mild_success": "A quiet partnership. A few bookings, mostly small dogs.",
            "mild_failure": "It wants its name first on the leaflet. You argue with a wall.",
            "failure": "It signs, then stretches long in the evening and takes its own bookings without telling you.",
            "critical_failure": "It turns out it took money in advance from forty sunbathers and disappeared. You pay them all back.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+M", "social": "+XS"},
            "money_lost": {"critical_failure": "-M"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Stay indoors until it gives up",
            "description": "No sun, no shadow, no dispute.",
            "critical_success": "Three dim days later it apologises, in mime, and throws in a week of unpaid overtime.",
            "success": "It gets bored in the gloom and drops the matter.",
            "mild_success": "It settles for you turning the big light on now and then.",
            "mild_failure": "It finds the bedside lamp and carries on arguing, huge, on the ceiling.",
            "failure": "You miss the fresh air far more than it does.",
            "critical_failure": "It leaves. For four days you cast nothing at all, and the post office won't serve you.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-M", "health": "-XS"},
        },
    ],
}
