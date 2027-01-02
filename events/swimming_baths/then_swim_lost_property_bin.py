# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_swim_lost_property_bin [swimming_baths/after_swim_lost_property_bin.py]: sort_it_all_out on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_swim_lost_property_bin, when "sort_it_all_out" went well.

EVENT = {
    "id": "then_swim_lost_property_bin",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_swim_lost_property_bin",
        "option": "sort_it_all_out",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Unclaimable Item",
    "description": "You **sorted through a lot of the leisure centre's lost property**. The woman on the desk has found something at the bottom that she won't touch: a swimming cap, still wet, labelled 1974.",
    "options": [
        {
            "label": "Find the owner",
            "description": "Somebody misses it",
            "critical_success": "A delighted old swimmer bursts into tears of joy and insists on giving you a crisp note for your trouble.",
            "success": "The owner turns up, puts it on and does a length.",
            "mild_success": "You find somebody who thinks it was theirs.",
            "mild_failure": "The trail ends at a locked trophy cupboard.",
            "failure": "You ask round the changing rooms and are asked to leave.",
            "critical_failure": "You offer it to the wrong lady, who takes it as a comment on her age.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Try it on",
            "description": "For science",
            "critical_success": "You swim like you've never swum, smoothly and for ages, as if you've been practising for fifty years.",
            "success": "A lovely swim with a faint smell of the seventies.",
            "mild_success": "A nice swim, a very tight head.",
            "mild_failure": "It squeaks on every stroke.",
            "failure": "It won't come off until teatime.",
            "critical_failure": "You do a length backwards at speed and flatten an aqua class.",
            "effects": {"fitness": "+M"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Put it back gently",
            "description": "Some things aren't ours",
            "critical_success": "The desk woman is so relieved to have a decision that she gives you a book of free swims.",
            "success": "It stays where it is. All feels right.",
            "mild_success": "It stays, though you both keep looking at it.",
            "mild_failure": "It's on top of the basket again next time.",
            "failure": "It leaves a damp patch on your bag.",
            "critical_failure": "It follows you home, dripping all the way, and you can't explain the puddle.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
