# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   net_spoon_war [internet_fame/comment_section_war.py]: challenge_them_to_a_soup_off on high success (in 5 to 16 days)
# --- End of story links ---

# Tea With SoupLord

EVENT = {
    "id": "net_souplord_tea",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "once": True,
    "title": "SoupLord Is Having People Round",
    "description": "xX_SoupLord_Xx, the retired teacher you now count as a friend, has invited you to lunch. It is soup. There is a place card, and next to it, three spoons.",
    "followup_only": True,
    "after": {
        "event": "net_spoon_war",
        "option": "challenge_them_to_a_soup_off",
        "outcome": "success",
        "in_days": [5, 16],
    },
    "options": [
        {
            "label": "Choose the correct spoon",
            "description": "It is a test.",
            "critical_success": "The round one. SoupLord weeps and gives you the family ladle and an envelope 'for the heir'.",
            "success": "You choose well and are asked back every month.",
            "mild_success": "Right spoon, wrong way up. It is noted kindly.",
            "mild_failure": "You take the pudding spoon. SoupLord goes very quiet.",
            "failure": "You use all three and they are not impressed.",
            "critical_failure": "You drink from the bowl. The online argument starts again that evening.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Bring bread and change the subject",
            "description": "Safer ground.",
            "critical_success": "A four-hour lunch and not one word about spoons. A true friendship.",
            "success": "Lovely bread, lovely soup, lovely afternoon.",
            "mild_success": "Nice, though SoupLord marks your manners out of ten.",
            "mild_failure": "It turns out SoupLord also has views on bread.",
            "failure": "You dip your bread in the soup. SoupLord never does that.",
            "critical_failure": "A second internet war begins over the crusts before pudding.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Send your apologies",
            "description": "Stop while you are still friends.",
            "critical_success": "SoupLord sends a flask round instead, and it's wonderful.",
            "success": "'Another time,' says SoupLord, warmly.",
            "mild_success": "'Another time,' says SoupLord, less warmly.",
            "mild_failure": "You get a photo of your empty chair.",
            "failure": "You get a poem about your empty chair.",
            "critical_failure": "SoupLord posts about it. It is day one of a new online argument.",
            "difficulty": "easy",
            "effects": {"stress": "-XS"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
