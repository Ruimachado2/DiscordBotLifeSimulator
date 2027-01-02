# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   money_buy_volcano [money_madness/rich_buy_volcano.py]: buy_the_volcano on a win (in 6 to 15 days)
# --- End of story links ---

# A happily bought volcano has started making noises.

EVENT = {
    "id": "money_volcano_rumbles",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Your Volcano Has Tummy Ache",
    "description": "Your volcano, the used one from LuxuryNonsense.biz, has begun to gurgle. The barbecue at the top slid off this morning. A leaflet through your door says the last owner 'always fed it on Sundays'.",
    "after": {
        "event": "money_buy_volcano",
        "option": "buy_the_volcano",
        "outcome": "win",
        "in_days": [6, 15],
    },
    "once": True,
    "options": [
        {
            "label": "Feed it a Sunday roast",
            "description": "Gravy and all.",
            "critical_success": "It burps up a handful of red jewels and goes back to sleep for a hundred years.",
            "success": "A contented rumble, a puff of smoke, and it dozes off. The barbecue is back on.",
            "mild_success": "It takes the potatoes and spits out the sprouts.",
            "mild_failure": "It wants seconds.",
            "failure": "Wrong gravy. Your guests' shoes are ruined and so is the patio.",
            "critical_failure": "It erupts, gently but all afternoon. You pay for the neighbouring village's windows.",
            "checks": {"intelligence": 1},
            "effects": {"money": "+M", "stress": "-M"},
            "money_lost": {"failure": "-S", "critical_failure": "-L"},
            "failure_effects": {"stress": 15},
        },
        {
            "label": "Open it to paying visitors",
            "description": "Nothing sells like a little danger.",
            "critical_success": "The gurgling is what everyone wants to see. Buses queue round the bottom and you can't count the money fast enough.",
            "success": "Visitors love it. Every rumble gets a round of applause and a queue at the gift shop.",
            "mild_success": "A modest season. One man asks for his money back because it didn't erupt.",
            "mild_failure": "It goes silent whenever anyone has paid.",
            "failure": "It spits ash on a coach party. Dry cleaning all round.",
            "critical_failure": "It eats the ticket booth, takings and all.",
            "checks": {"social": 1},
            "effects": {"money": "+L", "social": "+S"},
            "money_lost": {"failure": "-S", "critical_failure": "-L"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Return it to the website",
            "description": "Keep the receipt handy.",
            "critical_success": "LuxuryNonsense.biz refunds you twice by mistake and then ceases to exist.",
            "success": "A very large courier takes it away. You get most of your money back.",
            "mild_success": "You only get money to spend on their website. You now have that, and no volcano.",
            "mild_failure": "Returns are 'by post'. You look at the box. You look at the volcano.",
            "failure": "They charge a fee to take back the lava.",
            "critical_failure": "They send you a second one.",
            "checks": {"social": 1},
            "effects": {"money": "+M", "stress": "-M"},
            "money_lost": {"failure": "-M", "critical_failure": "-M"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
