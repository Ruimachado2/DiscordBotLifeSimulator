# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   money_get_rich_scheme [money_madness/broke_get_rich_scheme.py]: rent_out_your_shadow on a win (in 4 to 10 days)
# --- End of story links ---

# Follows a good week of renting out your shadow: the shadow has worked out the sums.

EVENT = {
    "id": "money_shadow_wages",
    "title": "Your Shadow Wants a Word",
    "description": "Ever since that week of renting it out to sunbathers, your shadow has been standing differently. This morning it is on the kitchen wall with its arms folded, pointing at your wallet.\n\nIt has, you gather, done the sums.",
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
            "failure": "You can't agree a figure. It works to rule and only turns up at noon.",
            "critical_failure": "It takes your whole wallet and spends the day at the seaside without you.",
            "checks": {"social": 1},
            "effects": {"money": "-S", "happiness": "+M", "stress": "-M"},
            "money_lost": {"critical_failure": "-M"},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Offer it a partnership",
            "description": "Fifty-fifty, shade and admin.",
            "critical_success": "The firm of You & Shadow is booked solid all summer. It handles the invoices, silently and perfectly.",
            "success": "It shakes on it. You do the talking, it does the shade, and the money is very welcome.",
            "mild_success": "A quiet partnership. A few bookings, mostly small dogs.",
            "mild_failure": "It wants its name first on the leaflet. You argue with a wall.",
            "failure": "It signs, then lengthens all evening and takes private bookings behind your back.",
            "critical_failure": "It turns out to have taken deposits from forty sunbathers and gone missing. You refund them all.",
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
            "mild_failure": "It finds the bedside lamp and continues the argument, enormous, on the ceiling.",
            "failure": "You miss the fresh air far more than it does.",
            "critical_failure": "It leaves. For four days you cast nothing at all, and the post office won't serve you.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-M", "health": "-XS"},
        },
    ],
}
