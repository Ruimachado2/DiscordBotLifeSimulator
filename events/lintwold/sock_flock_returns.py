# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   lintwold_sock_shepherds [lintwold/sock_shepherds.py]: set_the_whole_flock_free on a win (in 1 to 2 days)
# --- End of story links ---

# Follows setting the sock flock free (lintwold_sock_shepherds): lost things come back.

EVENT = {
    "id": "lintwold_socks_come_back",
    "title": "Lost Things Come Back",
    "description": "'Lost things come back,' says the shepherd. The flock you set loose has come back over the lint hills, and it hasn't come alone. There are thousands more socks now, and behind them a single, enormous, furious tumble-dryer sheet.",
    "place": "lintwold",
    "once": True,
    "after": {
        "event": "lintwold_sock_shepherds",
        "outcome": "win",
        "in_days": [1, 2],
        "option": "set_the_whole_flock_free",
    },
    "options": [
        {
            "label": "Stand with the shepherd",
            "description": "You caused some of this.",
            "critical_success": "You and the shepherd turn the whole flock with one coat hanger each. He weeps and gives you a pair of socks that actually match.",
            "success": "Between you, the socks are shut in a pen and the dryer sheet blows away. The shepherd nods: you're even now.",
            "mild_success": "You save most of them. The shepherd says 'most' in a tired voice.",
            "mild_failure": "You're swept along for half a mile, sock by sock.",
            "failure": "The dryer sheet wraps you up and leaves you smelling of washing powder.",
            "critical_failure": "You're buried. It takes the shepherd till what passes for morning to dig you out.",
            "effects": {"happiness": "+M", "social": "+S"},
            "checks": {"fitness": 1},
            "failure_effects": {"health": -15, "stress": "+XS"},
            "critical_failure_effects": {"health": -20, "stress": 25},
        },
        {
            "label": "Lead them somewhere nice",
            "description": "They only wanted a change of scene.",
            "critical_success": "You find them a warm valley with a radiator in it. They settle at once. Somewhere at home, a lost sock of yours turns up.",
            "success": "They follow you to a quiet hollow and doze off in pairs.",
            "mild_success": "They follow you, then you can't get them to stop.",
            "mild_failure": "You lead them into the Mothball Bandits. Everyone is annoyed.",
            "failure": "You lead them in a large circle, straight back to the shepherd.",
            "critical_failure": "You lead them into the Moth Duchess's pantry. She is thrilled. They are not.",
            "effects": {"happiness": "+S", "intelligence": "+M"},
            "checks": {"intelligence": 1},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Hide in a drawer",
            "description": "There's one lying around. It's Lintwold.",
            "critical_success": "In the drawer you find a button stash someone left long ago and, under it, a perfect night's sleep.",
            "success": "You wait it out. When you peep out, all is quiet.",
            "mild_success": "The drawer is already full of socks. They move over for you.",
            "mild_failure": "Someone shuts the drawer.",
            "failure": "The dryer sheet finds you. It's very thorough.",
            "critical_failure": "The drawer is one of the Duchess's. You wake to a moth in cardigan armour, looking at you and going 'tut, tut'.",
            "effects": {"stress": "-M"},
            "checks": {"stress": -1},
            "failure_effects": {"stress": "+XS"},
        },
    ],
}
