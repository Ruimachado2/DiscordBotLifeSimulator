# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   council_allotment_list [bureaucracy/council_allotment_list.py]: give_your_place_to_number_one on a win (in 2 to 8 days)
# --- End of story links ---

# Follows council_allotment_list, when "give_your_place_to_number_one" went well.

EVENT = {
    "id": "after_council_allotment_list_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "council_allotment_list",
        "option": "give_your_place_to_number_one",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Number One Has Soil",
    "description": "You gave your place on the list to the man at number one, and he has his allotment at last. He's standing in it, holding a spade, and admits he **has no idea what to do next**.",
    "options": [
        {
            "label": "Teach him the basics",
            "description": "Dig here, plant that",
            "critical_success": "He's a natural. By the end of the day he's hugging a bean pole and sharing his seed catalogue.",
            "success": "Onions are in. He's beaming.",
            "mild_success": "Something's planted. Neither of you is sure what.",
            "mild_failure": "He digs up his own path.",
            "failure": "You tread on the only seedlings.",
            "critical_failure": "He puts the fork through your foot, very apologetically.",
            "effects": {"social": "+M", "fitness": "+S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
        },
        {
            "label": "Set up a waiting bench",
            "description": "He misses waiting",
            "critical_success": "He waits on it happily for his marrows. Others come to wait too. It's the calmest spot in town.",
            "success": "He sits, he waits, he's content.",
            "mild_success": "He likes it, but keeps asking what number he is.",
            "mild_failure": "The bench sinks into his plot.",
            "failure": "Someone else claims to be next for the bench.",
            "critical_failure": "The council rules the bench a structure and fines you for it.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"fitness": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Split the harvest",
            "description": "You dig, he thinks",
            "critical_success": "The crop is enormous. You sell the surplus and share the takings.",
            "success": "A fair crop of early radishes and good company.",
            "mild_success": "You do most of the digging and get most of the chat.",
            "mild_failure": "The slugs take your half.",
            "failure": "He plants everything in one hole.",
            "critical_failure": "Nothing grows but the bill for the seeds.",
            "effects": {"happiness": "+S", "fitness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
