# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   job_cloud_namer [weird_jobs/cloud_namer.py]: give_them_grand_names on a win (in 6 to 16 days)
# May book:
#   wx_jealous_cloud [weather/jealous_cloud.py]: give_it_a_longer_title on high failure (in 2 to 6 days)
# --- End of story links ---

# A Cloud Answers to Its Name

EVENT = {
    "id": "wx_ministry_cloud",
    "stages": ["young_adult", "adult", "senior"],
    "after": {
        "event": "job_cloud_namer",
        "option": "give_them_grand_names",
        "outcome": "win",
        "in_days": [6, 16],
    },
    "once": True,
    "title": "A Cloud Answers to Its Name",
    "description": "A cloud has parked over your house and lowered itself to window height. You recognise it: one of the grandly named ones from your ledger. It seems to think a name that fine ought to come with a party.",
    "options": [
        {
            "label": "Throw it a party",
            "description": "Bunting, on a windy day.",
            "critical_success": "The whole sky turns up. A neighbour charges admission and splits it with you.",
            "success": "A lovely party. The cloud leaves a rainbow as a thank-you.",
            "mild_success": "It rains on the cake, fondly.",
            "mild_failure": "Nobody comes, and the cloud takes it out on the bunting.",
            "failure": "It invites a thundercloud. Things get loud.",
            "critical_failure": "Hail in the trifle and a window through. The window is yours to mend.",
            "effects": {"happiness": "+M", "social": "+M"},
            "money_lost": {"critical_failure": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Give it a longer title",
            "description": "Sir becomes Lord Admiral.",
            "critical_success": "It swells with pride and gives the whole county a golden week.",
            "success": "It sails off, delighted, and your garden gets just the right rain.",
            "mild_success": "It accepts, but wants it said in full.",
            "mild_failure": "You forget the middle bit and it drizzles.",
            "failure": "Another cloud hears and wants one too.",
            "critical_failure": "It's the same title as a rival cloud. It pours for hours.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
        },
        {
            "label": "Close the curtains",
            "description": "You're off duty.",
            "critical_success": "It takes the hint beautifully and waters your plants on the way out.",
            "success": "It drifts off after a while.",
            "mild_success": "It peers through the gap.",
            "mild_failure": "It rains on the glass in morse code.",
            "failure": "It waits outside all week.",
            "critical_failure": "It comes in down the chimney.",
            "effects": {"stress": "-M"},
            "difficulty": "easy",
        },
    ],
}
