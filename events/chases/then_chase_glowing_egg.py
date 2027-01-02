# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_chase_glowing_egg [chases/after_chase_glowing_egg.py]: sit_up_all_night_with_it on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_chase_glowing_egg, when "sit_up_all_night_with_it" went well.

EVENT = {
    "id": "then_chase_glowing_egg",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_chase_glowing_egg",
        "option": "sit_up_all_night_with_it",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Night-Light Chick",
    "description": "You were there when **Bertha's glowing egg hatched**. The chick has not forgotten: it has walked all the way to your door at bedtime, shining, and would like to come in.",
    "options": [
        {
            "label": "Let it stay the night",
            "description": "One night. In a shoebox.",
            "critical_success": "It sings you to sleep and leaves a golden feather on the pillow. You wake happier than you can say.",
            "success": "A soft glow all night, and a gentle goodbye at dawn.",
            "mild_success": "It glows rather brightly, but it's sweet.",
            "mild_failure": "It cheeps at every hour.",
            "failure": "It gets under the bed and shines through the floorboards.",
            "critical_failure": "Bertha arrives at three to collect it and takes the duvet.",
            "effects": {"happiness": "+L", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "kind",
        },
        {
            "label": "Walk it home",
            "description": "Bertha will be worried.",
            "critical_success": "Bertha greets you like family. The farmer loads you up with eggs and a purse for your trouble.",
            "success": "Home safe. The farmer is very grateful.",
            "mild_success": "It takes all evening, because chicks walk slowly.",
            "mild_failure": "It keeps following you back.",
            "failure": "It rains and you carry it inside your jumper.",
            "critical_failure": "Bertha thinks you stole it, chases you across three fields and settles the matter by sitting on you until spring.",
            "deadly": "Sat on by a hen for doing a good deed",
            "effects": {"fitness": "+S", "social": "+S"},
            "failure_effects": {"health": -15},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Read by its light",
            "description": "Don't waste the light.",
            "critical_success": "You finish a whole book by chick-light and understand every word. It looks very proud.",
            "success": "A cosy, clever evening.",
            "mild_success": "It dims whenever you turn a page.",
            "mild_failure": "It eats the bookmark.",
            "failure": "It pecks the last page out.",
            "critical_failure": "It hops in your cocoa and you both need a bath.",
            "effects": {"intelligence": "+M"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
        },
    ],
}
