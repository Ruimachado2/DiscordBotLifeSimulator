# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   family_extreme_grandparent [family_chaos/extreme_grandparent.py]: join_her_team on a win (in 6 to 15 days)
# --- End of story links ---

# Follows playing in Nana's world final (family_extreme_grandparent).

EVENT = {
    "id": "family_nana_rematch",
    "title": "The Grenade Rematch",
    "once": True,
    "stages": ["teen", "young_adult", "adult"],
    "description": "Since the final, Nana's rival GrandpaGrenade has not stopped posting. Tonight he's demanding a rematch, two against two, and Nana has sent you a single message: the cat-ear headset, and the words 'YOU'RE UP'.",
    "after": {
        "event": "family_extreme_grandparent",
        "option": "join_her_team",
        "outcome": "win",
        "in_days": [6, 15],
    },
    "options": [
        {
            "label": "Put the headset back on",
            "description": "You're a champion, officially.",
            "critical_success": "You actually hit something. Nana is so proud she splits the sponsor money down the middle.",
            "success": "You hide in a bush for the whole match while Nana wins it. Flawless teamwork.",
            "mild_success": "You win on points. Nana says your bad half was the internet's fault.",
            "mild_failure": "You walk into the same wall nine times.",
            "failure": "You blow yourself up in the first minute. GrandpaGrenade replays it, slowly.",
            "critical_failure": "You unplug Nana by accident at match point. She does not speak for a long while.",
            "effects": {"happiness": "+M", "money": "+S"},
            "checks": {"intelligence": 1},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Make her a proper supper instead",
            "description": "Champions have to eat.",
            "critical_success": "Fed on real food, Nana plays the game of her life and dedicates it to you in front of everyone.",
            "success": "Nana eats between rounds and says it beats the energy drink. High praise.",
            "mild_success": "She eats a bit, one-handed, without looking.",
            "mild_failure": "You put the plate on the controller.",
            "failure": "The soup goes in the console. The console stops.",
            "critical_failure": "You set off the smoke alarm live on stream. It goes viral among the over-eighties.",
            "effects": {"social": "+M"},
            "checks": {"social": 1},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Make peace with GrandpaGrenade",
            "description": "He might just be lonely.",
            "critical_success": "He is. By the end of the evening he and Nana are a doubles team and you're invited to the party.",
            "success": "He agrees to a friendly game, and sends you a very old toffee.",
            "mild_success": "He agrees to stop posting before breakfast.",
            "mild_failure": "He talks about his hip for an hour.",
            "failure": "He screenshots your message and Nana sees it. Traitor.",
            "critical_failure": "He thinks you're his new teammate. Nana thinks so too.",
            "effects": {"social": "+M", "stress": "-M"},
            "checks": {"social": 1},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
