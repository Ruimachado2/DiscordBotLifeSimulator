# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_gym_chads_birthday_cake [gym_chads/after_gym_chads_birthday_cake.py]: make_a_speech on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# Friendly visit: the gym chads like the character (standing 4+). Gym members only.

EVENT = {
    "id": "gym_chads_birthday_cake",
    "title": "The Chads Bake You a Cake",
    "description": (
        "You arrive at the gym and the lights are off. Then they're on, and forty bodybuilders "
        "are standing in a pyramid around a cake shaped like a kettlebell.\n\n"
        "It says WELL DONE, CHAMP in blue icing. Nobody has any idea what you did. They love you anyway."
    ),
    "conditions": {"flags": ["item_gym"], "rep": {"gym_chads": {"min": 4}}},
    "weight": 2,
    "options": [
        {
            "label": "Cut the cake",
            "description": "Everyone gets a slice, even Winston's mum.",
            "critical_success": "The cake is perfect, the speeches are beautiful and Bernadette hands you a gym towel embroidered with your name. You will never wash it.",
            "success": "A lovely cake, a lovely party and a lot of very large people singing very gently.",
            "mild_success": "The cake is a bit dry, because it's mostly protein powder. It's the thought that counts, and they've thought a lot.",
            "mild_failure": "The knife bends on the first cut. Three chads try. It becomes a team effort and takes an hour.",
            "failure": "The cake collapses when Winston hugs it. He is devastated and you spend the afternoon comforting him.",
            "critical_failure": "The kettlebell is real, and was inside the cake. It lands on your foot. They carry you out, weeping.",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"rep": {"gym_chads": "+1"}},
        },
        {
            "label": "Make a speech",
            "description": "They'll cry. Possibly all of them.",
            "critical_success": "Your speech is so touching that the pyramid collapses, in a good way. You're lifted onto shoulders and carried round the gym three times.",
            "success": "You say a few words about spotting and friendship. Every chad is in tears and Desmond has to sit down.",
            "mild_success": "Your speech is short and slightly muddled, but they cheer every sentence anyway.",
            "mild_failure": "You lose your place and say 'protein' three times. They say it back, solemnly, three times.",
            "failure": "You mention leg day by mistake and the room goes silent. Then Winston starts crying and they all comfort him.",
            "critical_failure": "You step back to gesture and fall off the stage into the cake. Everyone gasps, then cheers, because it's their favourite kind of mess.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "gym_chads_flex_off", "option": "enter_the_flex_off"}
                        ]
                    },
                    "success": "You mention the flex-off and all that oil and courage. Every chad is in tears and Desmond has to sit down.",
                    "mild_success": "Your flex-off story goes on a bit, but Winston silently says every word along with you.",
                    "failure": "You call your own flex-off pose 'not my best work'. The room goes silent. Then Winston starts crying.",
                },
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "radio_phone_in",
                                "option": "give_a_passionate_speech",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "Desmond heard you on Puddle FM and has been waiting for this. Every chad is in tears and Desmond has to sit down.",
                    "failure": "You start on tall hedges out of habit, drift into leg day and the room goes silent. Then Winston starts crying and they all comfort him.",
                },
            ],
        },
        {
            "label": "Take a slice home for later",
            "description": "In a napkin, like a thief.",
            "critical_success": "They load you up with cake, towels and a protein tub the size of a barrel. You've never felt so much like part of the family.",
            "success": "You go home with a slice and a warm glow, and the chads wave you off like a ship leaving harbour.",
            "mild_success": "You take a slice. It sits in your bag all day and smells faintly of vanilla and gym.",
            "mild_failure": "You try to sneak away and twenty chads see you. You are made to eat it there. It's lovely, but long.",
            "failure": "Your bag splits and the cake lands on the floor. Winston picks it up, eats it, and says 'still good'.",
            "critical_failure": "You are chased out by a joyful crowd who want you to stay. You hide in a bin until you're sure they've gone.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "stress": "-XS"},
            "failure_effects": {"happiness": "-XS"},
        },
    ],
}
