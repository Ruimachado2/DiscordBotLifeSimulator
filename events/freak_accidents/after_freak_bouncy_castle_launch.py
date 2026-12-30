# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   freak_bouncy_castle_launch [freak_accidents/bouncy_castle_launch.py]: throw_a_rope_to_the_vicar on a win (in 2 to 8 days)
# May book:
#   then_freak_bouncy_castle_launch [freak_accidents/then_freak_bouncy_castle_launch.py]: make_your_excuses on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows freak_bouncy_castle_launch, when "throw_a_rope_to_the_vicar" went well.

EVENT = {
    "id": "after_freak_bouncy_castle_launch",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "freak_bouncy_castle_launch",
        "option": "throw_a_rope_to_the_vicar",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Vicar's Favour",
    "description": "The **vicar caught your rope** and helped bring you and that bouncy castle down to earth. Now the vicar is on the doorstep with a tombola drum and a hopeful face. The fete needs a volunteer.",
    "options": [
        {
            "label": "Run the tombola",
            "description": "Pink ticket, anyone?",
            "critical_success": "The tombola raises a record sum and the vicar mentions you from the pulpit.",
            "success": "A cheerful afternoon of bath salts and winners.",
            "mild_success": "The takings are modest and the bath salts go unclaimed.",
            "mild_failure": "You win the top prize yourself and it looks bad.",
            "failure": "The drum flies open and tickets fill the air.",
            "critical_failure": "The drum rolls down the hill through the cake stall, and you pay for the cakes.",
            "effects": {"social": "+M", "happiness": "+S", "stress": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"critical_failure": "-S"},
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Guard the bouncy castle",
            "description": "Never again, on your watch.",
            "critical_success": "Not a peg moves all day. The castle's owner slips you a note for your trouble.",
            "success": "You keep it firmly on the ground and get a free go.",
            "mild_success": "You sit on the corner all day. It is surprisingly comfy.",
            "mild_failure": "A peg comes up and you spend an hour on your knees.",
            "failure": "You are bounced off your own post by a very large man.",
            "critical_failure": "A gust takes it again, with you, and the vicar just sighs and fetches the rope.",
            "effects": {"fitness": "+S", "happiness": "+M"},
            "failure_effects": {"health": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Make your excuses",
            "description": "You have done your fete.",
            "critical_success": "The vicar quite understands and leaves a slice of cake anyway.",
            "success": "A polite no, and a restful weekend.",
            "mild_success": "The vicar understands, sadly, for a long time.",
            "mild_failure": "You make up an excuse and then run into the vicar buying milk.",
            "failure": "Your excuse is read out in the parish newsletter.",
            "critical_failure": "The vicar offers to move the fete to your doorstep so you do not miss it.",
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "conduct": "selfish",
        },
    ],
}
