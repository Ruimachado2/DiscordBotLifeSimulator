# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   quiet_town_morning [quiet_town/morning.py]: any option (next day)
# Always books:
#   quiet_town_evening [quiet_town/evening.py]: any option (next day)
# --- End of story links ---

# The town goes quiet, part two of three.

EVENT = {
    "id": "quiet_town_afternoon",
    "title": "Still Nobody",
    "description": "A whole day, and they're not back. The tea's still warm. You've checked it several times.\n\nThe shop is open, with its lights on and its bell. The town hall clock is going, but it doesn't strike: it takes a breath, and changes its mind. The geese are walking up and down the high street in twos, looking in at the windows as if they're looking after the place.",
    "followup_only": True,
    "once": True,
    "options": [
        {
            "label": "Take what you need and leave the money",
            "description": "There's nobody to see. That's when it counts.",
            "critical_success": "You leave the right money, in a neat pile. The till opens by itself and gives you your change.",
            "success": "You leave the money and a note. By the time you're at the door the note has gone.",
            "mild_success": "You haven't the right change, so you owe the town fourpence. You write it on your hand.",
            "mild_failure": "You leave too much. It feels rude to go back.",
            "failure": "You ring the bell and wait to be served. It takes you an hour to stop.",
            "critical_failure": "You ring the bell. In the back room, somebody gets up from a chair. Nobody comes out.",
            "conduct": "honest",
            "effects": {"money": "-XS", "happiness": "+S"},
            "followup": {"event": "quiet_town_evening", "in_days": 1},
            "failure_followup": {"event": "quiet_town_evening", "in_days": 1},
        },
        {
            "label": "Play the church organ",
            "description": "Loudly. Somebody might hear.",
            "critical_success": "You can't play. You play beautifully. The geese file in and take the pews.",
            "success": "It fills the whole town, right up to the edges, and for a bit it isn't empty.",
            "mild_success": "You manage the one tune you know, nine times.",
            "mild_failure": "You stop, and the last note doesn't.",
            "failure": "You play a wrong note, and somewhere far off somebody tuts.",
            "critical_failure": "You play the first half of a tune. From the empty choir seats comes the second half.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "standing": {"critical_success": {"geese": "+1"}},
            "followup": {"event": "quiet_town_evening", "in_days": 1},
            "failure_followup": {"event": "quiet_town_evening", "in_days": 1},
        },
        {
            "label": "Walk to the edge of town",
            "description": "See how far the quiet goes.",
            "critical_success": "You get to the last house and look out. It's so still and so lovely that you stay until the light changes.",
            "success": "It goes as far as you can see. You turn back before you've decided to.",
            "mild_success": "You get as far as the sign. It says THANK YOU, and that's what it's always said.",
            "mild_failure": "You walk past the last house, and there's the first house.",
            "failure": "There's a chair at the edge of town, facing out. It's warm.",
            "critical_failure": "You walk out along the road for an hour. You can see somebody ahead, walking away. They've got your coat.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "stress": "+XS"},
            "followup": {"event": "quiet_town_evening", "in_days": 1},
            "failure_followup": {"event": "quiet_town_evening", "in_days": 1},
        },
        {
            "label": "Keep the town going",
            "description": "Water the plants, feed the cats, wind the clocks.",
            "critical_success": "You do every street. The cats walk with you, all of them, tails up, and not one of them makes a sound.",
            "success": "You water what's dry and wind what's stopped. It's a good day's work, and you sleep well on it.",
            "mild_success": "You do your own street, and one more.",
            "mild_failure": "You feed the cats. Then you notice there aren't any. The bowls are empty all the same.",
            "failure": "You overwater a fern. It's nobody's fault but yours. There isn't anybody else.",
            "critical_failure": "You wind the last clock, and all of them stop.",
            "conduct": "kind",
            "effects": {"happiness": "+S", "social": "+XS"},
            "standing": {"critical_success": {"neighbours": "+1"}},
            "followup": {"event": "quiet_town_evening", "in_days": 1},
            "failure_followup": {"event": "quiet_town_evening", "in_days": 1},
        },
    ],
}
