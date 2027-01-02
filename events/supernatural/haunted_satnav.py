# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_super_haunted_satnav [supernatural/after_super_haunted_satnav.py]: teach_him_modern_roads on a win (in 2 to 8 days)
#   after_super_haunted_satnav_badly [supernatural/after_super_haunted_satnav_badly.py]: teach_him_modern_roads on a loss (in 2 to 8 days)
# --- End of story links ---

# The Haunted Sat Nav

EVENT = {
    "id": "super_haunted_satnav",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Haunted Sat Nav",
    "description": 'The second-hand sat nav you bought online, to use on foot because it was cheaper than a map, has a new voice. It\'s a Victorian gentleman called Mr Pembleton, and he insists on directing you to places that were knocked down in 1874.\n\n"In three hundred yards," he announces, "turn left at the tannery. Mind the cholera."',
    "options": [
        {
            "label": "Follow his shortcut",
            "description": "He says the old river crossing is quicker.",
            "critical_success": "The old river crossing is still there, and it's gorgeous. You arrive early, refreshed, and Mr Pembleton hums a very old song all the way.",
            "success": "The shortcut works. Somehow you skip all the crowds by walking down a lane that isn't on any map made this century.",
            "mild_success": "You get there eventually, via a cobbled street that smells of horses and a very surprised chimney sweep.",
            "mild_failure": "The river crossing is a duck pond now. You sit in it for an hour while the ducks file a complaint.",
            "failure": 'The river crossing is a main road now. You end up on foot, going the wrong way round a roundabout, while Mr Pembleton shouts "Tally-ho!"',
            "critical_failure": "You follow him into a river that was filled in before your great-great-grandmother was born. It wasn't filled in very well.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": -25},
            "deadly": "Took the haunted sat nav's shortcut through 1874",
        },
        {
            "label": "Teach him modern roads",
            "text_variants": [
                {
                    "conditions": {
                        "experiences": ["driving"],
                    },
                    "success": "You passed your test, so you speak with authority. He loves roundabouts at once and calls them merry carriage wheels.",
                    "failure": "'And who taught YOU?' says Mr Pembleton. You mention your driving test. He mentions 1874.",
                },
            ],
            "description": "Patiently explain roundabouts to a ghost.",
            "critical_success": 'Mr Pembleton masters the M25, then sat nav slang, then rap. He now says "recalculating, innit". You\'re very proud.',
            "success": 'He loves roundabouts at once and calls them "merry carriage wheels". Directions are now perfect, if dramatic.',
            "mild_success": 'He learns roundabouts but refuses to accept traffic lights. "A lamp shall not command me!"',
            "mild_failure": "He understands, gets overexcited and starts directing you to every roundabout in the county, one after another.",
            "failure": "He thinks motorways are witchcraft and refuses to speak for a week, except to tut.",
            "critical_failure": 'He learns everything, then haunts the speed cameras. You get six tickets in one afternoon, for walking, all signed "Pembleton".',
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"intelligence": "+M", "happiness": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Change it to the robot voice",
            "description": "Settings, voice, anything else.",
            "critical_success": "The robot voice takes over and Mr Pembleton retires gracefully to the settings menu, where he writes you thank-you poems.",
            "success": "The robot voice is back. Mr Pembleton sulks, but he does let you get to work on time.",
            "mild_success": 'The robot voice works, but every so often it says "Good heavens" in a way robots shouldn\'t.',
            "mild_failure": "Mr Pembleton does an impression of the robot voice. It's very bad. He still sends you to the tannery.",
            "failure": 'The settings menu is now in old curly handwriting. Every option is "Victorian gentleman".',
            "critical_failure": "You press reset and now there are three Victorian gentlemen arguing about the best route to Bath.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "success": "The robot voice is back. Mr Pembleton sulks, but he does let you get where you're going on time.",
                }
            ],
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-M"},
        },
        {
            "label": "Sell it on",
            "conduct": "selfish",
            "description": "Let someone else get lost in history.",
            "critical_success": "A local history society pays a small fortune for it. Mr Pembleton is thrilled to be among people who appreciate a good tannery.",
            "success": 'It sells for a fair price. The buyer leaves a five-star review: "Arrived in 1874. Would travel again."',
            "mild_success": "It sells for a fiver to a man who seems to know exactly what he's buying. He winks. You don't like the wink.",
            "mild_failure": 'Nobody wants it. The listing gets one message: "Is this the one with Pembleton? No thank you."',
            "failure": "You post it off, and it's back on your doormat the next morning, already giving directions.",
            "critical_failure": 'You sell it, and Mr Pembleton moves into your phone instead. Your alarm now shouts "Rise, you idle scoundrel!"',
            "checks": {"social": 1, "money": 1},
            "critical_success_effects": {"money": 600},
            "effects": {"money": "+S", "stress": "-S"},
        },
        {
            "label": "Let Sir Reginald have a word",
            "description": "One Victorian to another.",
            "conditions": {
                "happened": [
                    {
                        "event": "time_victorian_lodger",
                        "option": "rent_him_the_spare_room",
                        "outcome": "win",
                    }
                ]
            },
            "critical_success": "Sir Reginald and Mr Pembleton turn out to belong to the same club. Between them you get a pretty route with no traffic, ever.",
            "success": "Sir Reginald explains the new road over breakfast. Mr Pembleton accepts it from a gentleman, and the directions are perfect.",
            "mild_success": "They agree on the route after a long talk about hats. You're only a bit late.",
            "mild_failure": "They start talking about old politics and you miss three turnings.",
            "failure": "Sir Reginald takes Mr Pembleton's side. You are directed to the tannery by both of them.",
            "critical_failure": "They declare a duel. Sir Reginald throws his glove in Mr Pembleton's face, which is the screen, and breaks it.",
            "checks": {"social": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
