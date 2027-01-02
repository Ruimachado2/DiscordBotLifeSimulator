# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   camp_little_blue_stove [camping/little_blue_stove.py]: lend on a win (in 3 to 8 days)
# --- End of story links ---

# The Stove Comes Home

EVENT = {
    "id": "camp_stove_comes_home",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "after": {
        "event": "camp_little_blue_stove",
        "option": "lend",
        "outcome": "win",
        "in_days": [3, 8],
    },
    "title": "The Stove Comes Home",
    "description": "The man from the next pitch has tracked you down. He's holding your little blue stove, polished like a trophy, and something wrapped in a tea towel.",
    "options": [
        {
            "label": "Accept the tea towel",
            "description": "It would be rude not to.",
            "critical_success": "It's all the savings in his biscuit tin, or at least the Tuesday tin. He will not take it back.",
            "success": "It's a pork pie and an envelope with a bit of thank-you money in it.",
            "mild_success": "It's half a pork pie. It's the thought that counts.",
            "mild_failure": "It's beans. Cold ones. From that night.",
            "failure": "It's his washing. He seems to think you offered.",
            "critical_failure": "It's something that was a pork pie a long while ago. You're ill all afternoon.",
            "difficulty": "easy",
            "effects": {
                "happiness": "+S",
            },
            "failure_effects": {
                "health": -15,
            },
            "money_gained": {
                "critical_success": "+M",
                "success": "+S",
            },
        },
        {
            "label": "Invite him in for tea",
            "key": "invite_him_in_for_a_brew",
            "description": "The stove is right there.",
            "critical_success": "He turns out to be the finest company in the county, and you now have a standing invitation to everything.",
            "success": "A lovely afternoon of tea and tent talk. You part as friends of the sensible sort.",
            "mild_success": "Nice enough, though he does go on about mallets.",
            "mild_failure": "He stays for six cups of tea and uses all your milk.",
            "failure": "He stays until dark and then asks which side of the tent is his.",
            "critical_failure": "He demonstrates lighting the stove and takes out your curtains.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "social": "+M",
                "stress": "-S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
        {
            "label": "Check the stove first",
            "description": "He did have it a while.",
            "critical_success": "He's fitted a second burner, a windshield and a tiny bottle opener. It's now the envy of every field.",
            "success": "It's cleaner than you've ever had it. He's even mended the knob.",
            "mild_success": "It works, though it now smells permanently of beans.",
            "mild_failure": "He watches you inspect it, wounded, and takes back the pork pie.",
            "failure": "It's not your stove. Yours was nicer, and he knows it.",
            "critical_failure": "It goes off like a rocket and leaves through the kitchen window, which you have to replace.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "intelligence": "+XS",
                "happiness": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
    ],
}
