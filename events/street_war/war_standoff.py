# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   war_aftermath [street_war/war_aftermath.py]: any option on a loss (next day)
# Always books:
#   neighbour_swan_custody [neighbours/swan_custody.py]: any option (in 8 to 18 days), if its conditions hold
# --- End of story links ---

# The Street War, an ending (after war_aftermath, when the treaty, mediation
# or victory claim failed): an uneasy truce. Sets war_standoff however the
# options go.

CLEAR = ["-war_side_street", "-war_side_aliens", "-war_diplomat", "-war_culprit", "-war_hero"]

EVENT = {
    "id": "war_standoff",
    "title": "An Uneasy Peace",
    "description": (
        "Nobody won. Nobody lost. Nobody is speaking to anyone. The saucer stays where it "
        "is, humming. The street stays where it is, twitching. The swan is on a plinth "
        "exactly halfway between the two, and both sides claim it.\n\n"
        "Notes now go back and forth, in alternate languages, pinned to the same lamp "
        "post. They've become, in a sense, a conversation. It's the first one in weeks."
    ),
    "followup_only": True,
    "options": [
        {
            "label": "Become the official note courier",
            "description": "Pins, an envelope and a lot of tact.",
            "critical_success": "Your notes are so well delivered that they stop being rude. By the end of the week they're asking after each other's health. Peace, of a sort, breaks out.",
            "success": "You carry notes both ways. Most are rude, but some are, for once, polite. It's progress.",
            "mild_success": "You carry notes both ways. You also read them, which you shouldn't. They're quite interesting.",
            "mild_failure": "You deliver one note to the wrong side. It was a recipe. It's now a declaration of war, in cake.",
            "failure": "You lose a note, which is catastrophic. Both sides think it was an insult, and it is.",
            "critical_failure": "You deliver a note that says 'I'M SORRY'. Both sides think it's from the other. It's from you.",
            "checks": {"social": 1},
            "effects": {"social": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["war_standoff", *CLEAR]},
            "failure_sets": {"flags": ["war_standoff", *CLEAR]},
        },
        {
            "label": "Put up a very tall fence",
            "description": "It's tasteful, and somewhat sturdy, and has a small gate for biscuits.",
            "critical_success": "The fence is a thing of beauty. Both sides admire it, and nobody can see anyone else. The peace is perfect, in a quiet, cardboard way.",
            "success": "The fence goes up. It's tall, it's sturdy and you can hear nothing from the other side. It's bliss.",
            "mild_success": "The fence goes up, a little wonky. It works, if you don't lean on it, or look at it, or have an opinion.",
            "mild_failure": "The fence is half a metre too tall. Both sides report it.",
            "failure": "The fence goes up in the wrong place. It's now across the saucer's driveway. The saucer isn't happy.",
            "critical_failure": "The fence goes up through the swan's plinth. The swan is now, officially, two swans.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S", "money": "-S"},
            "sets": {"flags": ["war_standoff", *CLEAR]},
            "failure_sets": {"flags": ["war_standoff", *CLEAR]},
        },
        {
            "label": "Take the blame, to end it",
            "description": "It's time. It's your fault, anyway, and it feels like the right thing.",
            "conditions": {"flags": ["war_culprit"]},
            "critical_success": "You take the blame, in full, in public. The silence is long, and then it breaks. Both sides, at last, forgive. It's not perfect, but it's a start.",
            "success": "You take the blame. Both sides take it, with a nod, and a cup of tea. It's all, finally, a bit over.",
            "mild_success": "You take the blame, and a few people take it, as a gift. The rest are still thinking.",
            "mild_failure": "You take the blame, and the aliens ask for it in writing. It takes three hours, and a stamp.",
            "failure": "You take the blame, and the whole street, with relief, agrees. It's a long, long week.",
            "critical_failure": "You take the blame, and the street votes on a punishment. It's a very long ballot.",
            "checks": {"social": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "sets": {"flags": ["war_standoff", *CLEAR], "rep": {"neighbours": "+2"}},
            "failure_sets": {"flags": ["war_standoff", *CLEAR], "rep": {"neighbours": "-1"}},
        },
    ],
}
