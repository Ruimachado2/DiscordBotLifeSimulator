# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_fete_tug_anchor [village_fete/after_fete_tug_anchor.py]: dig_your_heels_in on a win (in 2 to 8 days)
#   after_fete_tug_anchor_badly [village_fete/after_fete_tug_anchor_badly.py]: dig_your_heels_in on a loss (in 2 to 8 days)
# --- End of story links ---

# Anchor for the Tug of War

EVENT = {
    "id": "fete_tug_anchor",
    "stages": ["young_adult", "adult", "senior"],
    "title": "Anchor for the Tug of War",
    "description": "The village tug of war team is one person short, and they need someone strong for the end of the rope. The other team are from the next village and have been eating pies together in neat rows.",
    "options": [
        {
            "label": "Hold your ground",
            "key": "dig_your_heels_in",
            "description": "Stand firm, like a rock.",
            "critical_success": "You don't move an inch. The other village falls over like bowling pins and yours carries you round the field.",
            "success": "A long, grunting victory. You're bought squash by total strangers.",
            "mild_success": "You win on the third pull, mostly on your bottom.",
            "mild_failure": "You're dragged, slowly and politely, all the way to the next village.",
            "failure": "Your back gives up and stops working.",
            "critical_failure": "You're pulled face first through the whole mud patch and past the cake tent.",
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"health": -20},
            "checks": {"fitness": 1},
            "difficulty": "hard",
            "text_variants": [
                {
                    "conditions": {"flags": ["item_gym"], "cast": {"lifter": {"min": 1}}},
                    "success": "Bernadette taught you where to put your feet. A long, grunting victory, and somewhere a Chad is weeping with pride.",
                    "failure": "Your back gives up and stops working, and the Gym Chads rush over to be very sad about it with you.",
                },
                {
                    "conditions": {"flags": ["item_gym"]},
                    "success": "You put your feet where the poster at the gym says to. A long, grunting victory, and somewhere a Chad is weeping with pride.",
                    "failure": "Your back gives up and stops working, and the Gym Chads rush over to be very sad about it with you.",
                },
            ],
            "critical_failure_effects": {"health": -20},
        },
        {
            "label": "Shout the rhythm",
            "description": "Every team needs a voice.",
            "critical_success": "Your calling is so hypnotic that both teams obey it, and you simply tell theirs to let go.",
            "success": "Heave! Ho! It works beautifully and you're named honorary captain.",
            "mild_success": "Your team wins one pull and loses the next, but they liked the shouting.",
            "mild_failure": "You lose count and shout 'heave' at the wrong moment, repeatedly.",
            "failure": "Your voice goes on the second word.",
            "critical_failure": "You shout so passionately that the other team adopts you and your own stops speaking to you.",
            "effects": {"social": "+M"},
            "checks": {"social": 1},
        },
        {
            "label": "Tie the rope to your car",
            "description": "Nothing in the rules says you can't.",
            "critical_success": "Nobody notices, the other village flies, and the newspaper calls you the strongest person in the county.",
            "success": "A swift and suspicious victory. There are no questions, only admiring looks.",
            "mild_success": "You win, but a referee finds the knot and awards half a point.",
            "mild_failure": "You forgot the handbrake. Both teams watch your car roll gently into the hedge.",
            "failure": "The bumper comes off and is pulled triumphantly over the line by the other side.",
            "critical_failure": "The council arrives. Your bumper is in the duck pond and your name is in a file.",
            "effects": {"happiness": "+M"},
            "checks": {"intelligence": 1},
            "conditions": {"flags": ["item_car"], "experiences": ["driving"]},
            "money_lost": {"mild_failure": "-S", "failure": "-S", "critical_failure": "-M"},
            "failure_sets": {"rep": {"council": "-1"}},
        },
        {
            "label": "Loop your ball and chain round a post",
            "description": "Grizelda doesn't have to know.",
            "conditions": {"flags": ["ball_and_chain"]},
            "critical_success": "The rope could pull down a church and you wouldn't move. They name the post after you.",
            "success": "The iron holds. The other village pulls itself into a heap.",
            "mild_success": "You stay put, though the ball digs a line in the grass all the way to the cake tent.",
            "mild_failure": "The chain snags the referee, who's cross about it.",
            "failure": "The post comes up and you go with it, ball and all.",
            "critical_failure": "Grizelda notices. The ball rolls off down the field, taking you and both teams.",
            "effects": {"happiness": "+M", "social": "+S"},
            "checks": {"fitness": 1},
            "failure_effects": {"health": "-S"},
            "critical_failure_effects": {"health": -25, "stress": 20},
        },
    ],
}
