# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   moods_every_cat_in_town [moods/every_cat_in_town.py]: adopt_the_ginger_one on a win (in 5 to 14 days)
# --- End of story links ---

# The Ginger One's Tribute
# The cat you adopted off the doorstep starts paying rent.

EVENT = {
    "id": "moods_ginger_tribute",
    "once": True,
    "conditions": {"pets": {"min": 1}},
    "after": {
        "event": "moods_every_cat_in_town",
        "option": "adopt_the_ginger_one",
        "outcome": "win",
        "in_days": [5, 14],
    },
    "title": "The Ginger Cat Pays You",
    "description": "The ginger cat, the one that was in charge of the other thirteen, has left something on your pillow. Then on the mat. Then in your shoe.\n\nIt seems the other cats are still bringing it presents.",
    "options": [
        {
            "label": "Keep the presents",
            "key": "accept_the_tribute",
            "description": "Thank it sincerely.",
            "critical_success": "Today's present is a banknote, only a bit chewed. So is tomorrow's.",
            "success": "Coins, a button and a very good hair clip. The cat purrs at your gratitude.",
            "mild_success": "Mostly bottle tops, with one pound among them.",
            "mild_failure": "Today's present is a fish finger of unknown age.",
            "failure": "It's alive, it's a frog, and it has complaints.",
            "critical_failure": "It's the fishmonger's entire till drawer, and he has followed the trail.",
            "checks": {"happiness": 1},
            "effects": {"money": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Return it all",
            "conduct": "honest",
            "description": "Door to door, with apologies.",
            "critical_success": "The neighbours are so charmed that one bakes you a pie.",
            "success": "Gloves, keys and one set of false teeth all go home.",
            "mild_success": "Most of it finds an owner. The teeth remain unclaimed.",
            "mild_failure": "People want to know how you got their things.",
            "failure": "Someone tells the police you are a very busy, but very sorry, burglar.",
            "critical_failure": "The cat follows behind you, stealing everything back.",
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "sets": {"rep": {"neighbours": "+1"}},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Have a word with the cat",
            "description": "Lay down house rules.",
            "critical_success": "It listens, considers and agrees to bring only useful things, such as the lost remote.",
            "success": "A firm chat and a saucer of milk. The deliveries stop.",
            "mild_success": "It agrees to weekdays only.",
            "mild_failure": "It washes itself throughout your speech.",
            "failure": "It takes offence and brings you one enormous sock as a warning.",
            "critical_failure": "It calls the other thirteen back for a meeting about you.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
        },
    ],
}
