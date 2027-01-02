# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_friend_group_photo [friends/after_friend_group_photo.py]: do_a_silly_faces_one on a win (in 2 to 8 days)
# --- End of story links ---

# The Group Photo

EVENT = {
    "id": "friend_group_photo",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "Just One Group Photo",
    "description": "Your friends have come together for one nice group photo. Four tries in, someone has blinked, someone has a hand in the shot and someone is still looking for their good side.\n\nA stranger has been talked into taking the photo. They are really fed up.",
    "options": [
        {
            "label": "Direct the shot like a film set",
            "description": "Left a bit. No, your left.",
            "critical_success": "The shot is perfect. Everyone looks great and the stranger asks if they can keep a copy to show off their work.",
            "success": "You shout orders and the photo works. Everyone looks real, which is the best anyone can hope for.",
            "mild_success": "It works, mostly, apart from Dev's thumb. Dev's thumb is in every photo.",
            "mild_failure": "You direct for twenty minutes and the light goes. The sun sets and you have a photo of the pavement.",
            "failure": "Everyone gets bored of being directed and wanders off. You have a photo of you pointing.",
            "critical_failure": "You step back to check the framing and fall off the kerb. The stranger gets it all.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "+S"},
        },
        {
            "label": "Do a silly-faces one",
            "description": "Everyone ruins it together.",
            "critical_success": "It is the funniest photo of all time. It ends up on a mug within the month.",
            "success": "Everyone pulls a horrible face and the stranger laughs so hard they take six more.",
            "mild_success": "Most faces work. Priya looks serious, which is somehow funnier.",
            "mild_failure": "Half the group pull faces and the rest look politely baffled.",
            "failure": "Somebody sneezes mid-face. It is the last thing you will see of that photo.",
            "critical_failure": "Your face freezes that way for a full minute and you cannot stop laughing, so nobody can look at you.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+L", "stress": "-S"},
        },
        {
            "label": "Set the timer and run",
            "description": "No stranger required.",
            "critical_success": "You hit the timer, sprint into place and the photo catches everyone mid-laugh. It is the best one of the day.",
            "success": "The timer photo is shaky but warm. Everyone is a blur of delight.",
            "mild_success": "You are half in the photo and the other half is a pillar.",
            "mild_failure": "The phone slides off the wall and lands face down. You get a good shot of a wall.",
            "failure": "The timer goes off while you are still running. You are a streak.",
            "critical_failure": "The phone falls into a drain and the stranger is given a very polite glare as well.",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "family_group_photo"}]},
                    "success": "After fifteen goes at Auntie Maureen's family portrait, you can do this in your sleep. One press, one sprint, one perfect photo.",
                    "mild_success": "Maureen's tripod training pays off, mostly. One of you is a blur.",
                    "mild_failure": "Somebody puts a tea towel on their head. It's spreading.",
                },
                {
                    "conditions": {
                        "flags": ["best_friend"],
                        "happened": [
                            {
                                "event": "post_photo_booth",
                                "option": "squeeze_in_with_friend",
                                "outcome": "win",
                            },
                        ],
                    },
                    "success": "The timer photo is shaky but warm, and {friend} pins it next to your strip from the post office booth.",
                    "failure": "You are a streak. {friend} says the photo booth at the post office did this better.",
                },
            ],
            "checks": {"fitness": 1},
            "effects": {"happiness": "+S", "fitness": "+XS"},
        },
        {
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "success": "{friend} backs you at once. The group settles into a long, easy lunch and the photo is forgotten.",
                    "failure": "{friend} stays quiet, which is how you learn {friend} had been looking forward to it. Mel is hurt too.",
                }
            ],
            "label": "Suggest the photo is not needed",
            "description": "Be in the moment.",
            "critical_success": "Everyone agrees and the afternoon turns into one of the best you have ever had. Nobody remembers to check a phone for hours.",
            "success": "The group settles into a long, easy lunch and the photo is forgotten.",
            "mild_success": "Most people agree. Two quietly take a photo each anyway.",
            "mild_failure": "Everyone is a bit flat. 'In the moment' feels like a missing photo.",
            "failure": "Mel is hurt. She had already thought of words to put under it.",
            "critical_failure": "It rains and you have no photo of the best day of the year. Someone says 'told you'.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "social": "+S"},
        },
    ],
}
