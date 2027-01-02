# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_family_cousin_podcast [family_chaos/after_family_cousin_podcast.py]: take_over_the_podcast on a loss (in 2 to 8 days)
#   after_family_cousin_podcast_well [family_chaos/after_family_cousin_podcast_well.py]: take_over_the_podcast on a win (in 2 to 8 days)
# --- End of story links ---

# The Cousin's Podcast

EVENT = {
    "id": "family_cousin_podcast",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Cousin's Podcast",
    "description": (
        "Your cousin Kieran has started a podcast called 'Family Matters', "
        "and you are the first guest. He has a microphone the size of a "
        "cucumber and a cardboard box on the table to 'improve the sound'.\n\n"
        "'Just be yourself,' he says. 'And answer anything.' He has a list. "
        "It has forty-one questions."
    ),
    "options": [
        {
            "label": "Be charming and honest",
            "conduct": "honest",
            "description": "Answer properly. Be a good guest.",
            "critical_success": "Your answers are so warm and funny that Kieran gets his first five-star review, from a stranger. The family listens to it at Sunday lunch, and Nan cries.",
            "success": "The episode goes down well, and Kieran thanks you for 'giving it depth'. Three people you've never met send nice messages.",
            "mild_success": "You do fine and he edits out the long pause. Your voice sounds a little odd on the recording, but you're pleased.",
            "mild_failure": "You say something honest about Auntie Sue by accident. Kieran tells you it can be cut, and then doesn't.",
            "failure": "You tell far too much and the episode becomes a long list of secrets. Your mum rings you before it has finished.",
            "critical_failure": "You admit to something nobody knew in front of a live microphone. Kieran, thrilled, says the episode is his best yet, and shares it with everyone.",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {"event": "family_mum_viral", "option": "join_her_in_the_next_video"}
                        ]
                    },
                    "success": "Kieran's listeners have been waiting to hear from 'the cereal kid' in Mum's turnip video. You tell your side and three of them send cereal.",
                    "mild_failure": "Every question is about the turnip video. Every single one.",
                    "failure": "You say far too much about the pants. Kieran names the episode after them.",
                }
            ],
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S", "stress": "+M"},
        },
        {
            "label": "Take over the podcast",
            "description": "You have ideas. Kieran has a cucumber.",
            "critical_success": "You turn the show into a big hit. The mic works, the guests queue and Kieran, pleased, agrees to share the credits. You become 'the other cousin'.",
            "success": "Your questions are sharper than his and the episode is much better. Kieran quietly takes notes.",
            "mild_success": "You take over for ten minutes and Kieran takes it back with a polite cough. The finished show is a mix of you both.",
            "mild_failure": "Kieran sulks and goes back to his list. The episode becomes a quiet argument over a box.",
            "failure": "You push too hard, and Kieran says you have spoiled the mood of his cardboard. The recording stops.",
            "critical_failure": "You and Kieran argue on air for forty minutes, and the whole thing is uploaded by mistake. It has four thousand listens by morning.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"intelligence": "+S", "social": "+S"},
            "failure_effects": {"social": "-M", "stress": "+S"},
        },
        {
            "label": "Answer only in sound effects",
            "description": "Boing. Whoosh. A small honk.",
            "critical_success": "Your sound effects are so good that listeners ask for a spin-off. The episode, called 'Honk', is shared widely by people who like honks.",
            "success": "Kieran laughs so much he has to stop the recording. The honk is, for reasons unknown, the highlight of the episode.",
            "mild_success": "Some of the effects work and some sound like a kettle. Kieran says it's 'very artistic'.",
            "mild_failure": "You run out of sound effects at question twelve and begin humming. Kieran just waits.",
            "failure": "The sound effects are so bad that Kieran asks if you are alright. The family thinks you are, and says so, in a group chat.",
            "critical_failure": "You do a goose noise so good that something answers from the garden. Kieran's mic picks up forty replies.",
            "checks": {"happiness": 1, "social": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"social": "-S", "happiness": "-S"},
        },
        {
            "label": "Pretend the cardboard box is a person",
            "description": "It's quiet. It's well behaved. It listens.",
            "critical_success": "You interview the box so tenderly that Kieran, moved, names it 'Barry' and adds it to the credits. Barry gets more fan mail than either of you.",
            "success": "The box has a lot to say and you let it. Kieran laughs and decides the episode is very clever.",
            "mild_success": "The box gets a few good lines and a few awkward silences. Kieran says it has a presence.",
            "mild_failure": "Kieran does not know whether you are joking and does not ask. The recording has a long, strange pause.",
            "failure": "Kieran, offended on the box's behalf, says it is part of the team. You are asked to apologise to cardboard.",
            "critical_failure": "The box collapses mid-interview and Kieran stops the show to mourn it. The family watches in silence.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"happiness": "-S", "social": "-S"},
        },
    ],
}
