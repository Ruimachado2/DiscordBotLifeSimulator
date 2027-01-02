# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_faction_neighbours_feud [factions/after_faction_neighbours_feud.py]: put_up_a_really_tall_fence on a loss (in 2 to 8 days)
# --- End of story links ---

# Trouble: the neighbours hate the character.

EVENT = {
    "id": "faction_neighbours_feud",
    "title": "The Street Has Turned Against You",
    "description": "Your bins have been tipped over. Your post goes 'missing'. There's a petition going round, and you're fairly sure it's about you. The street's group chat went silent the moment you joined.\n\nThe neighbours have had enough of you.",
    "faction": "neighbours",
    "conditions": {"rep": {"neighbours": {"max": -4}}},
    "weight": 2,
    "options": [
        {
            "label": "Bake for the whole street",
            "description": "Nobody can stay angry at a lemon cake.",
            "critical_success": "Your cakes win them back, one door at a time. By Sunday, the petition is in the bin and you're invited to the street party.",
            "success": "Most of the street forgives you. The man at number 12 never will, but he's like that.",
            "mild_success": "They take the cakes and stay unfriendly. But they take the cakes.",
            "mild_failure": "You bake one cake with salt instead of sugar. That's the one they all talk about.",
            "failure": "They think the cakes are poisoned. Someone sends one off to be tested.",
            "critical_failure": "Your oven catches fire and takes half the kitchen. The fire brigade has to come. The petition grows.",
            "money_lost": {"critical_failure": -120},
            "checks": {"social": 1},
            "effects": {"social": "+M"},
            "failure_effects": {"stress": "+M", "money": "-S"},
            "sets": {"rep": {"neighbours": "+4"}},
            "text_variants": [
                {
                    "conditions": {
                        "experiences": [
                            "master_baker",
                        ],
                    },
                    "success": "No street can stay cross with a master baker. By teatime even number 12 has taken two.",
                    "mild_success": "The bread does most of the apologising for you.",
                    "failure": "They expected better from a master baker. A flat loaf is taken as an insult.",
                },
            ],
        },
        {
            "label": "Start a counter-petition",
            "description": "Two can play at that.",
            "critical_success": "Your counter-petition gets more signatures than theirs. The feud collapses, and you are, somehow, the street's leader now.",
            "success": "Your petition makes your point. People respect you, grudgingly.",
            "mild_success": "It gets six signatures, one of them your mum's.",
            "mild_failure": "Your petition gets everyone's names wrong. Some of them twice.",
            "failure": "Your petition makes it worse. Much worse. There's now a third petition.",
            "critical_failure": "Your petition ends up at the council, who open a file on you.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "standing": {"critical_failure": {"council": "-1"}},
            "sets": {"rep": {"council": "-1"}},
        },
        {
            "label": "Put up a really tall fence",
            "description": "Out of sight, out of mind.",
            "critical_success": "The fence is gorgeous. Nobody can see you, you can't see them, and the feud quietly dies out.",
            "success": "The fence works. You can't hear the gossip any more.",
            "mild_success": "It's a good fence. It blocks the sun, but it blocks the neighbours too.",
            "mild_failure": "The fence is half a metre too tall. Someone reports it.",
            "failure": "The fence falls on next door's gnome. The gnome was very loved.",
            "critical_failure": "The fence goes up on the wrong side of the line. It's now their fence.",
            "checks": {"money": 1},
            "effects": {"stress": "-M", "money": "-M"},
            "failure_effects": {"money": "-M", "stress": "+M"},
        },
        {
            "label": "Send {pet} round to make friends",
            "description": "Nobody can stay cross at {pet}.",
            "conditions": {"pets": {"min": 1}},
            "critical_success": "{pet} does the rounds and comes home with treats, a knitted coat and a full pardon for you.",
            "success": "One visit from {pet} and the group chat starts talking to you again.",
            "mild_success": "{pet} wins over the odd-numbered houses.",
            "mild_failure": "{pet} comes home. The neighbours keep the grudge.",
            "failure": "{pet} digs up number 12's prize bed.",
            "critical_failure": "{pet} moves in with next door, who say it's for its own good.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"rep": {"neighbours": "+3"}},
        },
    ],
}
