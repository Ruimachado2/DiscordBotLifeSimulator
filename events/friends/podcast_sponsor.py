# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   friend_podcast_guest [friends/podcast_guest.py]: say_yes on a win (in 8 to 20 days)
# --- End of story links ---

# Follows being a good guest on the sourdough podcast.

EVENT = {
    "id": "friend_podcast_sponsor",
    "stages": ["young_adult", "adult"],
    "once": True,
    "title": "A Word from Our Sponsor",
    "after": {
        "event": "friend_podcast_guest",
        "option": "say_yes",
        "outcome": "win",
        "in_days": [8, 20],
    },
    "description": "Since your episode, the sourdough podcast has gone from two listeners to nine hundred. A flour company wants to pay to be on it, your friend has gone pale, and the listeners keep writing in to ask when 'the guest' is coming back.",
    "options": [
        {
            "label": "Come back as co-host",
            "description": "You and the yeast thing.",
            "critical_success": "The pair of you are a sensation. The flour people double their offer and send a sack each.",
            "success": "A warm, silly, popular episode. Your share of the sponsor money arrives in a floury envelope.",
            "mild_success": "Good enough. The starter gets most of the fan mail.",
            "mild_failure": "You try to recreate the first episode and it shows.",
            "failure": "You talk over your friend for forty minutes.",
            "critical_failure": "You mention, live, that you buy sliced white.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "money": "+S"},
        },
        {
            "label": "Help them with the contract",
            "conduct": "kind",
            "description": "Check the small writing.",
            "critical_success": "You spot a line saying the company gets the starter's first child. Your friend weeps with thanks and pays you properly.",
            "success": "A much better deal, and a thank-you loaf.",
            "mild_success": "You tidy up the dates. Every little helps.",
            "mild_failure": "You read it twice and are none the wiser.",
            "failure": "You advise signing. They now have to say 'crumbtastic' every episode.",
            "critical_failure": "You send the sponsor your draft comments, including the rude one.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S", "money": "+S", "happiness": "+S"},
        },
        {
            "label": "Stay a humble listener",
            "description": "Fame isn't for you.",
            "critical_success": "You become the listener they read out every week. It is all the fame anyone needs.",
            "success": "You enjoy episode after episode on the bus, smugly, having been there first.",
            "mild_success": "You listen to most of them.",
            "mild_failure": "The listeners decide you fell out with the starter.",
            "failure": "Your friend thinks you don't care any more.",
            "critical_failure": "A new guest does your exact jokes.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
        },
    ],
}
