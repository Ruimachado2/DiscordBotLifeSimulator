# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   rebel_shed_tattoo [adolescence/shed_tattoo.py]: get_the_pigeon on a win (in 25 to 80 days)
# --- End of story links ---

# The Pigeon Wants a Word
# Follows Dez's pigeon tattoo.

EVENT = {
    "id": "rebel_pigeon_tattoo_stirs",
    "stages": ["young_adult", "adult"],
    "once": True,
    "after": {
        "event": "rebel_shed_tattoo",
        "option": "get_the_pigeon",
        "outcome": "win",
        "in_days": [25, 80],
    },
    "title": "The Pigeon Is Restless",
    "description": "The pigeon on your shoulder, the one Dez did in his shed, has started pacing.\n\nThis morning it was on your elbow, staring out of the window at the real ones. It keeps tapping you.",
    "options": [
        {
            "label": "Let it have a day out",
            "description": "Short sleeves. Town square.",
            "critical_success": "It hops off, leads the square's pigeons in a smart formation and hops back on with a chip for you.",
            "success": "It has a lovely flutter round your arms and settles down, content, for another year.",
            "mild_success": "It stays out a bit long and comes back on your ankle.",
            "mild_failure": "It gets into a squabble and returns with a feather missing, sulking.",
            "failure": "It stays out all night and you wait up, bare-shouldered and anxious.",
            "critical_failure": "It comes back with friends. There is not room on you for all of them.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Take it back to Dez",
            "description": "He should service it.",
            "critical_success": "Dez gives it a tiny inked window to look out of. The pigeon is thrilled.",
            "success": "Dez adds a perch and a saucer of crumbs. Peace returns.",
            "mild_success": "Dez adds a second pigeon for company. They bicker.",
            "mild_failure": "Dez is out. His last customer's tattoo blinks at you through the window.",
            "failure": "Dez sneezes mid-fix. The pigeon now has one very large foot.",
            "critical_failure": "Dez says it has wanted to be a swan all along, and starts before you can stop him.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "money": "-S"},
            "failure_effects": {"happiness": "-M"},
        },
        {
            "label": "Wear long sleeves",
            "description": "It can't want what it can't see.",
            "critical_success": "It goes to sleep in the warm and wakes much calmer.",
            "success": "Out of sight, out of mind. Mostly.",
            "mild_success": "Muffled cooing whenever a room goes quiet.",
            "mild_failure": "It migrates to your neck, above the collar.",
            "failure": "It pecks you from the inside all week.",
            "critical_failure": "It walks to your forehead and stays there to make a point.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "difficulty": "easy",
        },
    ],
}
