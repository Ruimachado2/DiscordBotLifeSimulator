# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   friend_flat_pack_wardrobe [friends/flat_pack_wardrobe.py]: hide_the_screws_and_say_nothing on high failure or mild failure or mild success or high success (in 4 to 10 days)
# --- End of story links ---

# Follows hiding the screws from the wardrobe.

EVENT = {
    "id": "friend_leftover_screws",
    "stages": ["young_adult", "adult"],
    "once": True,
    "title": "The Screws Remember",
    "description": "The wardrobe your friends helped you build has started to lean towards the bed. At night it says 'tick', and once, 'crunk'.\n\nThe little bag of screws is still where you hid it. You haven't been able to look at it.",
    "after": {
        "event": "friend_flat_pack_wardrobe",
        "option": "hide_the_screws_and_say_nothing",
        # Not when it folded flat at once, or stood for ten years.
        "outcome": ["failure", "mild_failure", "mild_success", "success"],
        "in_days": [4, 10],
    },
    "options": [
        {
            "label": "Put the screws back where they go",
            "description": "Find the holes. There must be holes.",
            "critical_success": "Every screw finds its home with a sweet little click, and behind the back panel you find a twenty-pound note.",
            "success": "The wardrobe straightens up and goes quiet.",
            "mild_success": "Most of them go in. It leans less.",
            "mild_failure": "You run out of holes before you run out of screws, which raises questions.",
            "failure": "The wardrobe collapses onto your foot, politely but firmly.",
            "critical_failure": "The whole thing folds flat with your best coat inside. It remains flat.",
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": 20},
            "effects": {"stress": "-M", "intelligence": "+S"},
        },
        {
            "label": "Ring your friends and confess",
            "conduct": "honest",
            "description": "A problem shared.",
            "critical_success": "They arrive with pizza, tools and a confession of their own: each of them hid some screws too. You've never been closer.",
            "success": "They come round, laugh, and fix it in an hour.",
            "mild_success": "One friend comes, looks, and says 'hm' for a while.",
            "mild_failure": "They say it was fine when they left, very firmly.",
            "failure": "They spend the evening arguing about whose side panel it was.",
            "critical_failure": "They worked it out weeks ago. They have been waiting for you to say.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+XS"},
        },
        {
            "label": "Wedge it with books",
            "description": "Engineering.",
            "critical_success": "Your wedge of paperbacks is so sound that you start reading your way up it, one book a night.",
            "success": "It holds. You sleep.",
            "mild_success": "It holds, as long as nobody closes the door.",
            "mild_failure": "You use a library book and it gets squashed.",
            "failure": "The books slide out at 3am, one by one, then all at once.",
            "critical_failure": "The wardrobe walks over the books and pins you to the bed until morning.",
            "effects": {"stress": "-M"},
        },
    ],
}
