# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   wanted_bartholomew_drops_by [wanted/bartholomew_drops_by.py]: give_him_a_nice_scratch on a win (in 4 to 10 days), if its conditions hold
# --- End of story links ---

# Starts the cult's hunt (data/wanted.py): borrowing the sacred llama.

EVENT = {
    "id": "wanted_sacred_llama",
    "title": "The Sacred Llama Is Unattended",
    "description": (
        "Behind the community centre, the Cult of the Lesser Llama has left their "
        "sacred llama, Bartholomew, tied to a bike rack while they sing inside. "
        "Bartholomew is wearing a tiny golden crown. Bartholomew is looking at you.\n\n"
        "Bartholomew seems bored."
    ),
    "options": [
        {
            "label": "Ride the llama home",
            "text_variants": [
                {
                    "conditions": {
                        "flags": ["signed_rockstar"],
                    },
                    "mild_success": "Half the street recognises you and asks for a photo. Bartholomew poses, then sits down. The cult knows exactly who to look for.",
                    "success": "You ride home past a crowd filming you. The videos are everywhere by teatime, and the cult doesn't need to ask who it was.",
                },
            ],
            "description": "Bartholomew deserves an adventure. So do you.",
            "critical_success": "You ride Bartholomew through town like a king. Children cheer. You keep the crown. The cult swears revenge from every window.",
            "success": "You ride the sacred llama home and he lives in your garden for a glorious afternoon before escaping. The cult knows it was you.",
            "mild_success": "Bartholomew carries you about halfway home, then sits down. You walk the rest. The cult is now hunting you.",
            "mild_failure": "Bartholomew spits at you and refuses to move. The cultists come out and make you pay a 'blessing fee'.",
            "failure": "Bartholomew throws you into a hedge. The cult fines you and sings at you until you pay.",
            "critical_failure": "Bartholomew kicks you clean over the bike rack. The cultists charge you for his emotional distress.",
            "checks": {"fitness": 1, "happiness": 1},
            "effects": {"happiness": "+L"},
            "failure_effects": {"health": "-S", "money": "-S"},
            "sets": {"flags": ["wanted_cult"], "rep": {"cult": "-3"}},
        },
        {
            "label": "Give him a nice scratch",
            "description": "Just a little one. Behind the ears.",
            "critical_success": "Bartholomew hums with joy. The cultists see it and declare you 'Friend of the Llama'.",
            "success": "Bartholomew leans into the scratch and closes his eyes. You feel blessed.",
            "mild_success": "He tolerates it. That's practically love, for a llama.",
            "mild_failure": "He sneezes on you. A lot.",
            "failure": "He spits in your eye. It stings all afternoon.",
            "critical_failure": "He bites your sleeve and won't let go until the cult comes out. It's very awkward.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "sets": {"rep": {"cult": "+1"}},
        },
        {
            "label": "Join the singing inside",
            "description": "Join in, and they'll want you back next week.",
            "critical_success": "Your voice moves the whole room. They make you an honorary member and give you soup.",
            "success": "The singing is strangely lovely. You leave calmer than you've been in weeks.",
            "mild_success": "You hum along. Nobody notices you don't know the words.",
            "mild_failure": "It's a four-hour song. You leave with a headache.",
            "failure": "You sing the wrong words very loudly. Everyone stops and stares.",
            "critical_failure": "You accidentally sign up for a twelve-week llama holiday course. You can't get the deposit back.",
            "checks": {"social": 1, "happiness": 1},
            "money_lost": {"critical_failure": -130},
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["llama_follower"]},
        },
        {
            "label": "Walk on by",
            "text_variants": [
                {
                    "conditions": {"rep": {"cult": {"min": 3}}},
                    "success": "You wave. A voice inside sings your name without looking up. You walk on, a friend of the fleece.",
                    "failure": "Bartholomew, who knows you well by now, follows you all the way home. The cult is a bit sad you didn't come in.",
                }
            ],
            "description": "Not your llama, not your problem.",
            "critical_success": "Bartholomew watches you go and gives a single approving nod. You feel strangely honoured all day.",
            "success": "You walk on. Life is simpler without llamas.",
            "mild_success": "You walk on, wondering. You'll always wonder.",
            "mild_failure": "Bartholomew follows you for a bit, then gives up. You feel guilty.",
            "failure": "Bartholomew follows you all the way home and the cult blames you anyway. You only just manage to talk your way out.",
            "critical_failure": "Bartholomew follows you home, eats your doormat and leaves. Nobody believes you.",
            "checks": {"stress": -1},
            "money_lost": {"critical_failure": "-XS"},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
