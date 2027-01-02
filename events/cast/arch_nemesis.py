# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   cast_rival_landlord_rent [cast/rival_landlord_rent.py]: move_house on extreme failure (in 1 to 3 days), if its conditions hold
#   cast_rival_neighbour_hedge [cast/rival_neighbour_hedge.py]: move_house on high failure (in 1 to 3 days), if its conditions hold
# --- End of story links ---

# When the rival hates you enough, they become an arch-nemesis.

EVENT = {
    "id": "cast_arch_nemesis",
    "title": "Your Great Enemy",
    "description": (
        "{rival} has finally lost their temper for good. There is now a huge advert board on the roundabout with your face on it and the words 'THIS PERSON RETURNS SHOPPING TROLLEYS BADLY'.\n\nA note through your door says: 'Midnight. The village green. Come alone. Bring a sword (or a sensible equivalent)'."
    ),
    "conditions": {"cast": {"rival": {"max": -4}}},
    "weight": 3,
    "options": [
        {
            "label": "Meet them at midnight",
            "description": "With a sword (a baguette).",
            "critical_success": "Your sword fight with bread on the village green becomes legend. {rival} gives up, drops their bread and leaves town for ever, muttering. You have won, and you know it.",
            "success": "You win the duel. {rival} storms off, beaten, and puts their house up for sale the next morning. Peace at last, and you walk a little taller.",
            "mild_success": "You both end up covered in breadcrumbs. Nobody wins, but {rival} respects you now, grudgingly.",
            "mild_failure": "{rival}'s baguette is longer. You retreat with dignity and a bruised elbow.",
            "failure": "{rival} brought a French stick, you brought a bread roll. You lose, badly, in front of a duck.",
            "critical_failure": "The duel gets out of hand. Someone falls in the pond. It's you. The duck is the only witness, and it's on {rival}'s side.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "stress": "-L"},
            "failure_effects": {"health": -25, "happiness": "-M"},
            "sets": {"cast": {"rival": "gone"}, "flags": ["mood_smug"]},
            "failure_sets": {"cast": {"rival": "-1"}},
            "deadly": "Lost a midnight baguette duel with an arch-nemesis",
        },
        {
            "label": "Put up a bigger advert board",
            "key": "put_up_a_bigger_billboard",
            "description": "Two can play at that game.",
            "critical_success": "Your advert board has lights, moving pictures and its own song. {rival} sees it, can't help laughing, and waves a white flag. The war is over.",
            "success": "Your board is bigger and funnier. The town takes your side. {rival} quietly takes theirs down.",
            "mild_success": "Your board goes up next to theirs. The town is enjoying the war a lot. So are you.",
            "mild_failure": "Your board has a spelling mistake. {rival} puts up a third board pointing it out.",
            "failure": "The council fines you both and puts up a board saying 'PLEASE STOP'. {rival} paid their fine before it was even asked for.",
            "critical_failure": "Your board falls onto {rival}'s car. It's only a little dented, but you're in court for a month.",
            "checks": {"intelligence": 1, "money": 1},
            "effects": {"social": "+M", "money": "-M"},
            "failure_effects": {"stress": "+M"},
            "sets": {"cast": {"rival": "+2"}},
            "failure_sets": {"cast": {"rival": "-1"}},
            "high_failure_sets": {"rep": {"council": "-2"}},
        },
        {
            "label": "Invite them for a cup of tea",
            "description": "Talk it out like adults. Terrifying.",
            "critical_success": "Over three pots of tea, you and {rival} discover you were both lonely. You laugh until you cry. The billboard comes down that night.",
            "success": "The tea is awkward, then less awkward. {rival} admits the billboard was 'a bit much'. Things calm down.",
            "mild_success": "You talk. Not much changes, but at least you both know the other one likes biscuits.",
            "mild_failure": "The tea goes cold while you both stare at each other. {rival} leaves without a word.",
            "failure": "{rival} accepts, then spends the whole visit criticising your kitchen. The war gets worse.",
            "critical_failure": "{rival} takes one sip, declares the tea 'an act of war', and throws the cup in the pond on the way out.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"rival": "+4"}},
            "failure_sets": {"cast": {"rival": "-1"}},
        },
        {
            "label": "Move house",
            "description": "Somewhere they'll never find you.",
            "critical_success": "You move to a lovely cottage with a view. {rival} never finds you. You finally sleep through the night.",
            "success": "You move across town. It costs a fortune, but {rival} is someone else's problem now.",
            "mild_success": "You move, and it's quiet. Every now and then you think you see {rival} in the supermarket. It's never them. Probably.",
            "mild_failure": "The removal van is booked by {rival}, who has your sofa 'lost'. You move anyway, without it.",
            "failure": "You move. The next day, {rival} moves in next door. 'What a coincidence,' they say.",
            "critical_failure": "You move into a new house, then discover {rival} is your new landlord.",
            "conditions": {"money": {"min": 60}, "living": ["shared", "own_place"]},
            "checks": {"money": 1},
            "effects": {"stress": "-L", "money": "-L"},
            "failure_effects": {"stress": "+M"},
            "sets": {
                "cast": {"rival": "gone"},
                "flags": ["-rival_neighbour", "-rival_landlord"],
            },
            "high_failure_sets": {"flags": ["rival_neighbour"]},
            "critical_failure_sets": {"flags": ["rival_landlord"]},
        },
    ],
}
