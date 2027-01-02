# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   friend_holiday_spreadsheet [friends/holiday_spreadsheet.py]: fill_it_in_properly on a win (in 2 to 8 days)
# May book:
#   then_friend_holiday_spreadsheet [friends/then_friend_holiday_spreadsheet.py]: define_the_vibes on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows friend_holiday_spreadsheet, when "fill_it_in_properly" went well.

EVENT = {
    "id": "after_friend_holiday_spreadsheet",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "friend_holiday_spreadsheet",
        "option": "fill_it_in_properly",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "title": "The Vibes Column",
    "description": "You filled in your part of the holiday spreadsheet like a responsible person, and the organiser noticed. They have now asked you to decide, for the whole group, **what goes under 'Vibes'**.",
    "options": [
        {
            "label": "Define the vibes",
            "description": "Write official guidance.",
            "critical_success": "Your three-point guide to Vibes is so clear that two friends cry. The holiday now has a motto.",
            "success": "You write 'relaxed, with chips'. It is adopted at once.",
            "mild_success": "Your guide is mostly accepted. 'Mild adventure' is still under review.",
            "mild_failure": "Your guide raises more questions than it answers. There is now a tab about your tab.",
            "failure": "Someone says your vibes are 'very spreadsheet'. It hurts more than it should.",
            "critical_failure": "Your guide splits the group into Beach People and Museum People, and they are not speaking.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Hold a vibe meeting",
            "description": "Let everyone have a say.",
            "critical_success": "The meeting turns into a lovely evening of snacks and holiday daydreams.",
            "success": "Everyone turns up and agrees within the hour, which is a record.",
            "mild_success": "Half of them turn up. The vibes are half decided.",
            "mild_failure": "The meeting goes on far too long and ends on whether a pasty counts as a meal.",
            "failure": "Nobody turns up but you and the snacks. You eat the snacks.",
            "critical_failure": "The meeting produces a second spreadsheet, and you are named as its owner.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
        },
        {
            "label": "Colour it yellow and say nothing",
            "description": "A colour is a vibe.",
            "critical_success": "Everyone reads deep meaning into your yellow and feels wonderful about it.",
            "success": "The group decides yellow is exactly right. You nod wisely.",
            "mild_success": "Yellow is accepted, with one request for a slightly warmer yellow.",
            "mild_failure": "Someone asks what the yellow means. You have no answer ready.",
            "failure": "Yellow already meant 'unpaid'. Lots of worried messages arrive.",
            "critical_failure": "Your yellow somehow spreads to all seven tabs and nobody can read anything.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
