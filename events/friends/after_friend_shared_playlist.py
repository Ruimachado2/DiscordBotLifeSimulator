# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   friend_shared_playlist [friends/shared_playlist.py]: delete_the_sea_shanty on a loss (in 2 to 8 days)
# May book:
#   then_friend_shared_playlist [friends/then_friend_shared_playlist.py]: turn_up_as_the_nan on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows friend_shared_playlist, when "delete_the_sea_shanty" went badly.

EVENT = {
    "id": "after_friend_shared_playlist",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "friend_shared_playlist",
        "option": "delete_the_sea_shanty",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Sea Song Night",
    "description": "Your attempt to delete the sea shanty (an old sailors' song) from the shared playlist went badly. Someone has now organised **a shanty night** and your name has been put down to lead the chorus.",
    "options": [
        {
            "label": "Lead it with all your heart",
            "key": "lead_it_with_gusto",
            "description": "Say sorry, loudly.",
            "critical_success": "You sing it so loudly and happily that three passers-by join in and all is forgiven for ever.",
            "success": "A lively chorus. Your shanty debt is paid.",
            "mild_success": "You get the words half right and the spirit entirely right.",
            "mild_failure": "You start too high and everyone has to stop and begin again.",
            "failure": "You forget the second line and fill it with humming. They notice.",
            "critical_failure": "Your voice cracks so badly that someone records it and adds it to the playlist.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"social": 1},
        },
        {
            "label": "Hide at the back with a tambourine",
            "description": "Technically taking part.",
            "critical_success": "Your tambourine work is so fine that nobody remembers who was meant to sing.",
            "success": "You shake it in roughly the right places and get away without any shame.",
            "mild_success": "You're spotted once, and give them a single 'heave ho'.",
            "mild_failure": "The tambourine is very loud and always slightly late.",
            "failure": "They pull you to the front, tambourine and all.",
            "critical_failure": "The tambourine flies out of your hand and lands in someone's soup.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Turn up as the nan",
            "description": "Do a hymn that is even better than the shanty.",
            "critical_success": "Your hymn is so lovely that the shanty crowd weeps and swaps sides.",
            "success": "It gets a huge laugh and a warm round of applause.",
            "mild_success": "Some laugh. Some join in. One asks if you're all right.",
            "mild_failure": "Nobody gets the joke until you explain it, twice.",
            "failure": "The real nan's grandchild is there and looks at you for a long time.",
            "critical_failure": "You're banned from the chorus, the shared drinks money and the crisps.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
