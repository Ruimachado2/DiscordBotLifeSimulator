# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   friend_leftover_screws [friends/leftover_screws.py]: hide_the_screws_and_say_nothing on high failure or mild failure or mild success or high success (in 4 to 10 days)
# --- End of story links ---

# The Flat-Pack Wardrobe

EVENT = {
    "id": "friend_flat_pack_wardrobe",
    "stages": ["young_adult", "adult"],
    "title": "The Wardrobe With Leftovers",
    "description": "Your friends have come over to help you build a wardrobe. Two hours later it stands upright, wobbles gently and has a small bag of screws left over.\n\nNobody wants to be the one to say where they came from.",
    "options": [
        {
            "label": "Take it all apart again",
            "description": "Find the missing step.",
            "critical_success": "You find the step. You find a second step nobody knew existed. The wardrobe now stands like a rock and you are all very proud.",
            "success": "You rebuild it properly. The screws go home to where they belong and the doors close with a satisfying click.",
            "mild_success": "It takes another hour but the wardrobe is better. One screw remains, and you call it a spare.",
            "mild_failure": "You take it apart and cannot remember how any of it went. Tea is made in silence.",
            "failure": "You rebuild it back to front. The doors now open into the wall.",
            "critical_failure": "You take it apart and discover you had built it into the carpet. The carpet is staying.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "+S", "social": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "camp_seventeen_poles",
                                "option": "follow_the_instructions",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "After seventeen poles and the wrong instructions, a wardrobe is nothing. The doors click shut.",
                    "failure": "You swap part nine for part twelve, which worked on a tent. The doors now open into the wall.",
                },
            ],
        },
        {
            "label": "Hide the screws and say nothing",
            "conduct": "shifty",
            "description": "It stands. That is enough.",
            "critical_success": "The wardrobe stands for ten years. You eventually find the screws in a biscuit tin and feel nothing.",
            "success": "The wardrobe holds. Everyone nods and pretends it was a great success.",
            "mild_success": "It leans a little, but you wedge a folded beer mat under it and move on.",
            "mild_failure": "The wardrobe creaks at night in a way that sounds like a comment.",
            "failure": "The door falls off the next morning. You blame the hinges.",
            "critical_failure": "The whole thing folds flat as you hang your first coat. Your friends hear the crash from the pub.",
            "checks": {"intelligence": -1},
            "effects": {"stress": "-S", "happiness": "+S"},
        },
        {
            "label": "Order pizza and call it done",
            "description": "Keep everyone happy first, build it properly second.",
            "critical_success": "The pizza is excellent, the mood is wonderful, and Mel says the wardrobe looks 'lived in'. It is a very good evening.",
            "success": "Everyone eats on the floor and agrees it was a team effort.",
            "mild_success": "The pizza is fine and the wardrobe is fine. Everyone is a bit fine.",
            "mild_failure": "The pizza arrives with the wrong toppings. Someone says they are allergic and is not.",
            "failure": "A slice lands on the wardrobe. The grease finds the screw holes.",
            "critical_failure": "The delivery driver walks past and the wardrobe falls on you, all thirty-two panels. The pizza is unharmed.",
            "checks": {"social": 1},
            "effects": {"money": "-XS", "happiness": "+M", "social": "+S"},
            "deadly": "Flattened by a flat-pack wardrobe",
        },
        {
            "label": "Take a photo and call it a feature",
            "description": "Call the style 'rustic'.",
            "critical_success": "The photo goes round your friends and three of them ask where to buy one. You are briefly a furniture designer.",
            "success": "Your friends decide the lean is 'charming'. You agree wholeheartedly.",
            "mild_success": "A couple of people like the photo. One of them is your mum.",
            "mild_failure": "Your friends point out the lean is not a lean but a slope.",
            "failure": "The photo gets shared with the caption 'build quality'.",
            "critical_failure": "The photo gets shared by the furniture company, with a warning notice.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+S", "social": "+S", "stress": "+XS"},
        },
    ],
}
