# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fete_coconut_shy [village_fete/coconut_shy.py]: inspect_the_posts on a win (in 2 to 8 days)
# May book:
#   then_fete_coconut_shy [village_fete/then_fete_coconut_shy.py]: take_the_coconut_and_go on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows fete_coconut_shy, when "inspect_the_posts" went well.

EVENT = {
    "id": "after_fete_coconut_shy",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "fete_coconut_shy",
        "option": "inspect_the_posts",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Coconut Man's Offer",
    "description": "**You found out what was holding those coconuts on**, and the stallholder knows you know. He's turned up with his cap in his hands and a coconut in a bag, asking for help to run an honest stall.",
    "options": [
        {
            "label": "Help him run it fair",
            "description": "No glue this time.",
            "critical_success": "It's the most popular stall in the county, and your share of the takings is handsome.",
            "success": "Coconuts fall, children cheer, everyone's happy.",
            "mild_success": "It's fair. So fair he runs out of coconuts by noon.",
            "mild_failure": "The posts are so loose that the wind wins.",
            "failure": "A coconut lands on your foot.",
            "critical_failure": "He 'helps' with a dab of glue and everyone thinks it was you.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "health": "-XS"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
        },
        {
            "label": "Keep an eye on him",
            "description": "Trust him, but check.",
            "critical_success": "You catch him out so cleverly that he reforms on the spot and shakes your hand.",
            "success": "He behaves beautifully under your gaze.",
            "mild_success": "He behaves, mostly, when you're looking.",
            "mild_failure": "You prod a post and get sap on everything.",
            "failure": "He switches to a ring toss stall while your back's turned.",
            "critical_failure": "You accuse an honest coconut in front of the whole fete.",
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
        },
        {
            "label": "Take the coconut and go",
            "description": "A small, hairy fee.",
            "critical_success": "The coconut is delicious, and there's a rolled-up note inside the bag.",
            "success": "A nice coconut and a quiet life.",
            "mild_success": "You can't open it.",
            "mild_failure": "You open it with a door and regret the door.",
            "failure": "It's one of the glued ones, and now it's glued to you.",
            "critical_failure": "People see you take it and call it a bribe.",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
