# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   bus_heritage_railway [public_transport/heritage_railway.py]: any option on a win (in 10 to 22 days)
# --- End of story links ---

# Gala Day on the Little Line

EVENT = {
    "id": "bus_gala_day",
    "after": {"event": "bus_heritage_railway", "outcome": "win", "in_days": [10, 22]},
    "once": True,
    "title": "Gala Day on the Little Line",
    "description": "The Lower Snoddington Steam Railway remembers its volunteers. Gala day is coming, the stationmaster has lost his voice, and somebody has put your name down next to his hat.",
    "options": [
        {
            "label": "Wear the hat",
            "description": "Run the whole gala.",
            "critical_success": "Every train is on time for the first day in forty years. The committee presents you with an envelope.",
            "success": "A splendid gala. Your share of the takings is pressed into your hand.",
            "mild_success": "A decent gala, apart from the afternoon.",
            "mild_failure": "You send both trains to the same platform. There is only one platform.",
            "failure": "The hat falls over your eyes all day.",
            "critical_failure": "You flag off the train with Mayor {mayor} still climbing aboard.",
            "effects": {"social": "+L", "money": "+S"},
            "difficulty": "hard",
            "standing": {"critical_failure": {"council": "-1"}},
        },
        {
            "label": "Give the rides to the children",
            "description": "Tickets, waves and toffees.",
            "critical_success": "The children vote you best grown-up of the year, which is not easily won.",
            "success": "A happy queue and a happier train.",
            "mild_success": "Only one child is sick, but he is thorough.",
            "mild_failure": "You run out of toffees by ten.",
            "failure": "The children form a union.",
            "critical_failure": "You leave one of them at the far end, delighted.",
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Just come and watch",
            "description": "With a bun.",
            "critical_success": "You're spotted and carried to the front to cut the cake.",
            "success": "A lovely day out, steam and all.",
            "mild_success": "You get a face full of smoke.",
            "mild_failure": "Somebody hands you a shovel anyway.",
            "failure": "The bun goes under the wheels.",
            "critical_failure": "You're recognised, scolded and made to wash up until dark.",
            "effects": {"stress": "-M", "health": "+XS"},
            "difficulty": "easy",
        },
    ],
}
