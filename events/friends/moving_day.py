# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_friend_moving_day [friends/after_friend_moving_day.py]: pivot on a loss (in 2 to 8 days)
#   after_friend_moving_day_well [friends/after_friend_moving_day_well.py]: pivot on a win (in 2 to 8 days)
# --- End of story links ---

# The Sofa That Would Not Move

EVENT = {
    "id": "friend_moving_day",
    "stages": ["young_adult", "adult"],
    "title": "The Sofa That Would Not Move",
    "description": (
        "Your friend is moving to a fourth-floor flat and promised pizza for help. Six hours in, the sofa is stuck on the second landing. It has stopped moving, and you feel it is doing it to annoy you.\n\nSomebody says 'pivot' (turn it!) for the ninetieth time. The sofa creaks, almost as if it's laughing."
    ),
    "options": [
        {
            "label": "Turn it",
            "key": "pivot",
            "description": "One more go. TURN IT.",
            "critical_success": "The sofa slides round the corner like it's on ice. Everyone cheers, and the pizza is waiting on top as though it planned it.",
            "success": "With one perfect turn the sofa pops free. You become known across the building as 'the Pivot'.",
            "mild_success": "It moves, but only after you remove its legs, its cushions and some of the banister.",
            "mild_failure": "You turn it into a new, worse position. It's now upside down and somehow higher than before.",
            "failure": "The sofa turns you instead. You are pinned to the wall for forty minutes while the pizza goes cold.",
            "critical_failure": "The sofa drops down a whole floor on to your foot, then settles in the hallway for good. Everyone in the building starts using it as their shared sofa.",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "friend_flat_pack_wardrobe"}]},
                    "success": "After the wardrobe business you respect furniture. One perfect turn and the sofa pops free.",
                    "mild_success": "The sofa moves. Nobody mentions that it's lost a few screws, and you certainly don't.",
                    "mild_failure": "Your mate remembers your wardrobe and asks you to 'just hold the door'.",
                }
            ],
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"social": "+M", "fitness": "+S"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Hoist it up the outside of the building",
            "description": "Ropes, a window and a lot of confidence.",
            "critical_success": "You pull it up the wall like a rope expert. A crowd gathers below and claps, and a moving company passing by offers you a job.",
            "success": "The sofa glides up the building and through the window. You're a hero, and there's pizza.",
            "mild_success": "The sofa gets in, though the window doesn't survive. Your friend now has a living room with a cold wind through it.",
            "mild_failure": "The rope snaps at the second floor. The sofa lands in a skip, where a fox moves in at once.",
            "failure": "You lean out to guide it and end up swinging from the rope. The fire brigade are not impressed.",
            "critical_failure": "You and the sofa go out of the window together. Only the sofa survives, and the fox keeps it.",
            "checks": {"fitness": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+L", "stress": "+S"},
            "failure_effects": {"health": -30},
            "deadly": "Fell four floors helping a mate with a sofa. The sofa was fine",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "camp_seventeen_poles",
                                "option": "follow_the_instructions",
                                "outcome": "big_win",
                            },
                        ],
                    },
                    "success": "You tie it up with the skill that once got the wrong tent up, and the sofa glides in at the window.",
                },
            ],
        },
        {
            "label": "Cut it in half",
            "description": "Two small sofas are still sofas.",
            "critical_success": "You saw it neatly in two and your mate now has two armchairs. Interior designers call it 'bold'.",
            "success": "The halves fit up the stairs easily, and with some strong tape they almost look like one sofa again.",
            "mild_success": "It works, but you discover £3.20, two remotes and a hamster living in the middle.",
            "mild_failure": "The sofa is a sofa bed. The metal frame snaps shut on your saw and keeps it.",
            "failure": "Halfway through, you realise it's the neighbour's sofa. They're standing behind you, holding a mug.",
            "critical_failure": "You cut through a spring that throws the saw down the stairs. It only just misses the landlord, who is now very much involved.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "money": "-XS"},
            "money_gained": {"mild_success": 3},
            "standing": {"failure": {"neighbours": "-1"}},
        },
        {
            "label": "Sneak off with the pizza",
            "description": "They'll never notice. Probably.",
            "critical_success": "You slip away with two pizzas and a garlic bread. Nobody notices, and your mate later thanks you for 'all your help'.",
            "success": "You enjoy a quiet pizza in the park. When you return, the sofa has somehow been moved. You take some credit.",
            "mild_success": "You get away with one slice before the others see the empty box. They're cross, but full of pizza is better than empty.",
            "mild_failure": "Your mate spots you on the street with the box. You're allowed to stay friends, but you're carrying the fridge.",
            "failure": "Everybody sees you go. The new flat's housewarming invitations go out without your name.",
            "critical_failure": "You trip over the sofa while sneaking past and cartwheel the pizza into the stairwell. Everyone is hungry and furious with you.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"social": "-M"},
        },
        {
            "label": "Lift it like a fridge",
            "description": "You've got the belt for this.",
            "conditions": {"flags": ["item_fridge_lifters_belt"]},
            "critical_success": "You put the sofa on your back and walk it up four flights without a pause. The whole building comes out to clap and your mate buys every pizza in town.",
            "success": "Up it goes, in one. Your mate hasn't stopped staring at the belt.",
            "mild_success": "You get it up, though the banister didn't.",
            "mild_failure": "The belt creaks. The sofa stays put. So does everyone's opinion of the belt.",
            "failure": "You lift the sofa, the landing carpet and a neighbour.",
            "critical_failure": "The belt gives way mid-flight and the sofa rides you all the way down.",
            "checks": {"health": 1, "fitness": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "standing": {"failure": {"neighbours": "-1"}},
        },
    ],
}
