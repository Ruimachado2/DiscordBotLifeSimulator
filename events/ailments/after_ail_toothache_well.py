# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   ail_toothache [ailments/toothache.py]: tie_it_to_a_door on a win (in 2 to 8 days)
# --- End of story links ---

# Follows ail_toothache, when "tie_it_to_a_door" went well.

EVENT = {
    "id": "after_ail_toothache_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "ail_toothache",
        "option": "tie_it_to_a_door",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "A Note Under the Pillow",
    "description": "Your door-handle dentistry got that tooth out. This morning there's a tiny envelope on your pillow from **the Tooth Fairy's Accounts Department**, querying your method.",
    "options": [
        {
            "label": "Fill in their form",
            "description": "Method: one door",
            "critical_success": "They're so impressed that you receive a back payment for every tooth you've ever lost.",
            "success": "The form is accepted and a shiny coin appears by breakfast.",
            "mild_success": "You get half a coin, pending a review of the door.",
            "mild_failure": "They ask for the door's date of birth.",
            "failure": "Your claim is refused: doors are not an approved provider.",
            "critical_failure": "They send a bill for unsupervised extraction.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Haggle for a better rate",
            "description": "That was a big tooth",
            "critical_success": "You say it was a very special back tooth. They pay more, and ask you to teach their own bargainers.",
            "success": "They add a little extra for size.",
            "mild_success": "You get the standard rate and a sticker.",
            "mild_failure": "A very small accountant hangs up on you, with a very small click.",
            "failure": "The rate goes down. You didn't know that could happen.",
            "critical_failure": "The fairies ban you for ever and fine you for being rude.",
            "effects": {"happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Keep the tooth",
            "description": "Some things aren't for sale",
            "critical_success": "You mount it on a cotton reel. Visitors queue to hear the story of the door.",
            "success": "It stays with you. You feel oddly complete.",
            "mild_success": "You keep it, then lose it, then find it in a slipper.",
            "mild_failure": "The envelopes keep coming, one a night.",
            "failure": "Something tiny rummages through your drawers until dawn.",
            "critical_failure": "You wake to find your pillow neatly unstitched.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "money_lost": {"critical_failure": "-XS"},
        },
    ],
}
