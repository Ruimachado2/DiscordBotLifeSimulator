# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_celeb_weather_presenter_storm [celebrity_encounters/after_celeb_weather_presenter_storm.py]: hide_in_the_cupboard_under_the_stairs on a win (in 2 to 8 days)
# --- End of story links ---

# The Weather Is Coming to You

EVENT = {
    "id": "celeb_weather_presenter_storm",
    "title": "The Weather Is Coming to You",
    "description": (
        "Gale Thunderbuns, the most dramatic TV weather presenter in the country, points at a map live on TV and announces a 'small tornado' over your back garden at 4pm.\n\nAt 3:55pm her TV van screeches up your drive. She is wearing a raincoat and looks completely confident."
    ),
    "options": [
        {
            "label": "Chase the tornado with her",
            "description": "She has a van, a camera and no fear.",
            "critical_success": "You film the tornado from inside it. It gently puts you down in a field of sunflowers. The film wins every prize there is.",
            "success": "You get as close to the tornado as the length of a wheelie bin. Gale calls you 'a natural'. The film is on the news for a week.",
            "mild_success": "You see the tornado, briefly, from behind a hedge. It's more of a windy swirl, but Gale talks about it like the end of the world.",
            "mild_failure": "The van gets stuck in a puddle. The tornado wanders off to bother a garden centre. You push the van home in the rain.",
            "failure": "The tornado picks you up, spins you round your street twice and drops you in next door's pond. Gale says 'and that's the weather'.",
            "critical_failure": "The tornado takes a liking to you and follows you around the county. You spend the night being chased by weather.",
            "checks": {"fitness": 1, "health": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L", "social": "+M", "stress": "+S"},
            "failure_effects": {"health": -30},
            "sets": {"flags": ["mood_viral"]},
            "deadly": "Chased the weather forecast a bit too literally",
        },
        {
            "label": "Become her weather assistant",
            "description": "Hold the umbrella. Point at clouds.",
            "critical_success": "You point at a cloud and it rains on cue. Gale is speechless. The channel offers you your own segment, 'Clouds With Pals'.",
            "success": "You hold the umbrella so steadily that Gale gives you a signed weather gauge and says your name on TV.",
            "mild_success": "You point at the wrong cloud on live TV, but it turns out to be the right one. Nobody notices but you.",
            "mild_failure": "The umbrella turns inside out on camera and drags you halfway down the street. Viewers assume it's part of the forecast.",
            "failure": "You say on live TV that it will snow in July. So many people phone that the lines break. Gale stops returning your calls.",
            "critical_failure": "You knock over the weather map and reveal Gale's secret: it's all drawn by a cat called Derek. Derek is furious with you.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Hide in the cupboard under the stairs",
            "description": "Weather is someone else's problem.",
            "critical_success": "You find a box of forgotten biscuits and an old radio. You have the cosiest afternoon of your life while the sky does its thing.",
            "success": "You sit it out with a torch and a book. The tornado turns out to be a stiff breeze. Lovely afternoon.",
            "mild_success": "It's cramped and smells of hoover, but you're safe and quite relaxed.",
            "mild_failure": "The door jams. You spend four hours in the dark listening to Gale shouting 'it's coming!' through the letterbox.",
            "failure": "The cupboard is already occupied by a very territorial spider. You lose the staring contest.",
            "critical_failure": "The tornado misses you completely but takes the rest of the house. You're left standing in a cupboard in an empty field.",
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "happiness": "+S"},
            "money_lost": {"critical_failure": "-L"},
        },
        {
            "label": "Argue that the forecast is wrong",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "net_weather_petition"}]},
                    "success": "'The petition person,' says Gale. It stays sunny, as requested by forty thousand signatures. She buys you an ice cream through gritted teeth. The neighbours, in shorts, are very grateful.",
                    "mild_success": "It drizzles. Gale says your petition can't have it both ways, and you shake hands.",
                    "failure": "'Ask the sky to try harder, did you?' says Gale. The tornado arrives behind you, trying very hard, and takes your shed.",
                }
            ],
            "description": "It's clearly going to be sunny.",
            "critical_success": "The sun comes out, a rainbow appears over your house and Gale says on TV that you were right. Weather scientists start quoting you.",
            "success": "It stays sunny. Gale grumbles, then buys you an ice cream. Your neighbours call you 'the human barometer'.",
            "mild_success": "It drizzles, so you're both a bit right. You shake hands and agree never to speak of it again.",
            "mild_failure": "It hails. Just on you. Gale says nothing, but she doesn't need to.",
            "failure": "Mid-argument, the tornado arrives behind you and takes your shed. Gale points at it without a word.",
            "critical_failure": "A bolt of lightning hits the spot you were pointing at, which was your own wheelie bin. Gale replays it every night that week.",
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-M", "failure": "-M"},
            "effects": {"intelligence": "+S", "happiness": "+M"},
            "standing": {"success": {"neighbours": "+1"}},
            "sets": {"flags": ["mood_smug"]},
        },
    ],
}
