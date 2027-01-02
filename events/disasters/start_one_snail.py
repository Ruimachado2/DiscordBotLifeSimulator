# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   disaster_gordon_escapes [disasters/gordon_the_snail.py]: adopt_the_snail on a win (in 7 to 18 days), if its conditions hold
# --- End of story links ---

# Can start a spreading snail infestation (data/disasters.py).

EVENT = {
    "id": "disaster_start_one_snail",
    "title": "Just One Snail",
    "description": (
        "There's a snail on your kitchen window. Inside. It's quite a nice snail, "
        "with a stripy shell. It's looking at you.\n\n"
        "You can't help noticing a faint silvery trail leading back to a crack in the "
        "skirting board. Quite a lot of silvery trails, actually."
    ),
    "options": [
        {
            "label": "Pop it outside and seal the crack",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "disaster_fight_the_snails"}]},
                    "success": "You've seen how this goes. Snail out, crack filled, and a stern look at the skirting board. No more snails.",
                    "failure": "You've seen how this goes, and here it goes. Snails pour out like a slow, wet waterfall.",
                }
            ],
            "description": "Send it out politely and fill the crack.",
            "critical_success": "Snail out, crack sealed, and you find a family of hedgehogs in the garden who'll eat any others. Problem solved.",
            "success": "The snail goes back to the garden and the crack is filled. No more snails.",
            "mild_success": "You seal the crack, though the filler is lumpy. It holds.",
            "mild_failure": "You seal the wrong crack. The next morning there are forty snails on the window.",
            "failure": "You open the crack wider trying to seal it. Snails pour out like a slow, wet waterfall.",
            "critical_failure": "Behind the skirting board is a snail city. You've just knocked on its front door.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "failure_sets": {"flags": ["disaster_snails"]},
        },
        {
            "label": "Adopt the snail",
            "conduct": "kind",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "disaster_gordon_escapes"}]},
                    "success": "Another jar goes on the windowsill. Gordon taught you to keep the lid on. The new one seems happy.",
                    "failure": "The new one was not a boy either. Now there are hundreds of them.",
                }
            ],
            "description": "His name is Gordon now.",
            "critical_success": "Gordon is a delight. He lives in a jar with a leaf and you love him. No other snails come. He's an only snail.",
            "success": "Gordon settles into a jar on the windowsill. He seems happy. You're happy, and he's yours now.",
            "mild_success": "Gordon lives in a jar. He keeps escaping, but he always comes back.",
            "mild_failure": "Gordon has friends. Gordon invites his friends. The infestation begins.",
            "failure": "Gordon was not a boy. Gordon has had babies. Hundreds of them.",
            "critical_failure": "Gordon was the scout. The army arrives at dawn.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-S"},
            "failure_sets": {"flags": ["disaster_snails"]},
            "sets": {"pets": "+1"},
        },
        {
            "label": "Ignore it",
            "description": "One snail never hurt anyone.",
            "critical_success": "The snail leaves by itself, and takes its trails with it. Mystery solved.",
            "success": "The snail wanders off. You don't see another one.",
            "mild_success": "You see one or two more, but they leave on their own.",
            "mild_failure": "One snail becomes ten. Ten becomes a hundred. Ignoring it didn't work.",
            "failure": "The next morning there are snails in your shoes. All your shoes.",
            "critical_failure": "The snails are everywhere, and one of them is wearing the stripy shell like a crown.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "failure_sets": {"flags": ["disaster_snails"]},
        },
        {
            "label": "Ask the hedgehogs to help",
            "key": "ask_the_hedgehogs_to_see_to_it",
            "description": "Your old hotel guests owe you a favour.",
            "critical_success": "The hedgehogs who work nights take every snail back to the garden and leave you a very good leaf.",
            "success": "A hedgehog arrives, talks to them quietly and the trails stop.",
            "mild_success": "They move the snail out, then stay for supper.",
            "mild_failure": "They arrive after their nap, by which time there are rather more snails.",
            "failure": "The hedgehogs say indoor work is not in the agreement.",
            "critical_failure": "The hedgehogs and the snails make a deal, and you are not part of it.",
            "conditions": {"flags": ["hedgehog_friends"]},
            "checks": {"social": 1},
            "effects": {"happiness": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "failure_sets": {"flags": ["disaster_snails"]},
        },
    ],
}
