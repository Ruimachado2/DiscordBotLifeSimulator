# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_net_reaction_face [internet_fame/after_net_reaction_face.py]: hide_indoors_until_it_blows_over on a win (in 2 to 8 days)
#   after_net_reaction_face_badly [internet_fame/after_net_reaction_face_badly.py]: hide_indoors_until_it_blows_over on a loss (in 2 to 8 days)
# --- End of story links ---

# The Reaction Face

EVENT = {
    "id": "net_reaction_face",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Reaction Face",
    "description": (
        "Someone screenshotted your face from a blurry group video, the exact moment you "
        "heard bad news about a sandwich. It is now the internet's favourite reaction picture. "
        "It's under every post about disappointment, betrayal and slightly warm lemonade.\n\n"
        "Strangers recognise you in the shop and make the face at you. You are not sure how to feel."
    ),
    "options": [
        {
            "label": "Make the face on purpose",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "net_viral_sneeze"}]},
                    "success": "First the Sneeze, now the Face. You do it again, it goes round the world and the shopkeeper gives you a free sandwich.",
                    "failure": "You pull the face too hard and a woman asks if it's another sneeze coming. Several people take cover.",
                }
            ],
            "description": "If they want it, give it to them.",
            "critical_success": "Your deliberate face is even better than the original. A greetings card company licenses it and you are paid in a surprising amount of cash.",
            "success": "Your recreation goes round the world. People cheer when you pull the face in the queue, and the shopkeeper gives you a free pasty.",
            "mild_success": "People enjoy the face, but they keep saying the first one was more natural. You still feel a bit famous.",
            "mild_failure": "The face comes out as a smirk. The internet decides you're only doing it for attention and posts the first one instead.",
            "failure": "You pull the face too hard in public and a woman asks if you're having a stroke. You are not, but the story spreads.",
            "critical_failure": "You hold the face for a whole bus journey. Someone films it, and the caption says 'bus face has finally snapped'.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+M", "happiness": "+M", "money": "+XS"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Ask them to take it down",
            "description": "Politely. Then less politely.",
            "critical_success": "The poster is mortified, deletes it and sends you a fruit basket. Several copies vanish by themselves, and the quiet is lovely.",
            "success": "The main account takes it down. A few copies linger, but the worst of it is over.",
            "mild_success": "They take down their version but write a long post about it, so people now make the face about you complaining.",
            "mild_failure": "They reply with the face. Their followers reply with the face. There are faces everywhere, for ever.",
            "failure": "Your request is screenshotted and becomes a second meme: 'Face Asks For Peace'. It does very well.",
            "critical_failure": "Your angry message gets the face added to it in capital letters. A newspaper runs both pictures side by side.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": 15},
        },
        {
            "label": "Hide indoors until it blows over",
            "description": "Nobody can make the face at you through the curtains.",
            "critical_success": "Three days later a cat doing a backflip takes over the internet and you are completely forgotten. Bliss.",
            "success": "A week of tea, toast and old films, and the world moves on. You come out refreshed.",
            "mild_success": "It mostly blows over, though the milkman still gives you a knowing look.",
            "mild_failure": "You run out of biscuits on day two and have to go out in sunglasses. A stranger spots you immediately.",
            "failure": "You miss a delivery, a bill and a birthday while hiding. The face is still going strong.",
            "critical_failure": "Someone posts that you've vanished, and a hashtag demands to know where you are. Neighbours start knocking.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "money_lost": {"failure": "-XS"},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Sell the face",
            "description": "It's your face. Someone should pay for it.",
            "critical_success": "A company that makes crisps pays you a lot to put your face on a special packet called 'Sour Cream and Disappointment'. They sell out.",
            "success": "You sell a run of mugs with your face on. They sell well, and you cry only a little.",
            "mild_success": "A small sticker shop pays you a few pounds and a box of stickers. Your face is now on the back of a lot of laptops.",
            "mild_failure": "You print forty T-shirts and sell six. The rest become your new pyjamas.",
            "failure": "You find out the original video belonged to your cousin, who wants half. And the mugs.",
            "critical_failure": "The printing company misspells your face's caption and sends fifty mugs reading 'Disapointed Person'. The internet is merciless.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+M", "social": "+XS"},
            "failure_effects": {"money": "-S"},
        },
    ],
}
