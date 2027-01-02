# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fete_waggiest_tail [village_fete/waggiest_tail.py]: give_it_to_the_ferret on a win (in 3 to 8 days)
# --- End of story links ---

# Follows giving Waggiest Tail to the ferret.

EVENT = {
    "id": "fete_ferret_fan",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "after": {
        "event": "fete_waggiest_tail",
        "option": "give_it_to_the_ferret",
        "outcome": "win",
        "in_days": [3, 8],
    },
    "once": True,
    "title": "The Ferret's Comeback Tour",
    "description": "The ferret's owner is at your door with a scrapbook. Since you gave it Waggiest Tail, the ferret has opened a shed, a raffle and, apparently, a fan club.",
    "options": [
        {
            "label": "Become the ferret's manager",
            "description": "It has potential. And teeth.",
            "critical_success": "The ferret opens a garden centre to a big crowd, and your share comes in a thick envelope of money.",
            "success": "A nice little tour of church halls. The owner shares the money with you.",
            "mild_success": "One booking, at a jumble sale. The ferret sleeps through it.",
            "mild_failure": "The ferret refuses to wag on cue, and the crowd wants to know why.",
            "failure": "It escapes into the vicar's cardigan in the middle of a signing.",
            "critical_failure": "The ferret fires you by biting the contract in half, and then you.",
            "effects": {"money": "+M", "social": "+S"},
            "checks": {"intelligence": 1, "stress": -1},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Join the fan club",
            "description": "There's a badge.",
            "critical_success": "You're made president on the spot. There's a sash with a little paw on it.",
            "success": "Lovely people, good biscuits, and a newsletter you'll actually read.",
            "mild_success": "You go once and keep the badge.",
            "mild_failure": "You admit you only picked it for a laugh. The room goes cold.",
            "failure": "You're asked to recite the ferret's life story and get the middle wrong.",
            "critical_failure": "They vote you out of the club in the same minute you join it.",
            "effects": {"social": "+M", "happiness": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Say it only happened once",
            "key": "say_it_was_a_one_off",
            "description": "Winning once is enough.",
            "critical_success": "The owner nods, thanks you for believing once, and leaves you a jar of honey.",
            "success": "They take it well. The ferret gives your shoe one last wag.",
            "mild_success": "They leave quietly, feeling a bit sad.",
            "mild_failure": "The owner stands on the step for a long while with the scrapbook open.",
            "failure": "The ferret gives you a look you'll see again at night.",
            "critical_failure": "The fan club turns up after tea, with placards.",
            "effects": {"stress": "-S"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
