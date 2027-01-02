# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_celeb_quiz_host_checkout [celebrity_encounters/after_celeb_quiz_host_checkout.py]: pretend_you_haven_t_heard on a loss (in 2 to 8 days)
#   after_celeb_quiz_host_checkout_well [celebrity_encounters/after_celeb_quiz_host_checkout_well.py]: pretend_you_haven_t_heard on a win (in 2 to 8 days)
# --- End of story links ---

# The Quiz Host at the Checkout

EVENT = {
    "id": "celeb_quiz_host_checkout",
    "stages": ["young_adult", "adult", "senior"],
    "title": "The Quiz Host at the Checkout",
    "description": (
        "Rex Brannigan, who presents the Saturday night TV quiz 'Think Twice, Mate', is at the next till in the supermarket. He cannot stop asking quiz questions. He is asking the cashier whether she would like to 'phone a friend' about buying a shopping bag.\n\nThe cashier has noticed you. Rex sees that you are watching. He points at you and says, 'You, sir or madam, for ten points.'"
    ),
    "options": [
        {
            "label": "Take the question",
            "description": "Be brave and try.",
            "critical_success": "You answer every question in a row, even one about a country that doesn't exist. Rex gives you a plastic trophy and loud cheers.",
            "success": "You get the answer right and the whole queue applauds. Rex pays for your shopping with a wink.",
            "mild_success": "You get it half right. Rex says 'close, but not close enough' and gives you a packet of biscuits as a small prize.",
            "mild_failure": "You can't think of the answer to a very easy question. Rex makes the buzzer noise with his mouth and the queue looks sorry for you.",
            "failure": "You get it wrong in front of two hundred shoppers. Rex gives you a sad little 'ahh' and says your name wrongly.",
            "critical_failure": "You answer so wrongly that Rex stops, takes off his glasses and asks if you are quite all right. The cashier gives you a look of pity.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"success": "+S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "sport_pub_quiz_final"}]},
                    "success": "You've played in a quiz league final. A supermarket queue does not scare you. Your answer is correct, and Rex pays for your shopping with a wink.",
                    "mild_success": "'Weren't you in the league final?' says Rex. You're so pleased you only half-get it, and take the biscuits.",
                    "failure": "'League finalist, this one!' Rex tells two hundred shoppers, just before you get it wrong.",
                },
            ],
        },
        {
            "label": "Phone a friend",
            "description": "Get help. That's what it's for.",
            "critical_success": "Your friend answers on the first ring, knows the answer and gets a mention on the show. They are insufferable for weeks, but it's worth it.",
            "success": "Your friend gets it right. The queue cheers for them, not you, but you take a modest bow anyway.",
            "mild_success": "Your friend answers while eating, and it takes four goes to understand them, but they are right in the end.",
            "mild_failure": "Your friend picks up and asks why you are calling them from a supermarket. You never find out the answer.",
            "failure": "The phone goes to voicemail and Rex makes you leave a message, which gets played on the till speaker.",
            "critical_failure": "You call the wrong person by mistake and ask your boss about the capital of Peru. They have a lot to say.",
            "performance_lost": {"critical_failure": "-M"},
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_failure": "You call the wrong person by mistake and ask your old headteacher about the capital of Peru. They have a lot to say.",
                }
            ],
            "checks": {"social": 1},
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Pretend you haven't heard",
            "description": "Stare at the chewing gum shelf.",
            "critical_success": "You become so interested in the chewing gum that Rex gives up. You leave with a gum-related discount nobody can explain.",
            "success": "You scan your shopping in total silence. Rex eventually picks on a toddler, who is brilliant at it.",
            "mild_success": "Rex lets it go but says 'passing on that one' so loudly that people turn round.",
            "mild_failure": "Rex describes you ignoring him like a sports reporter. It is not as funny as he thinks.",
            "failure": "Rex follows you to the car park, asking questions all the way. Each one is harder than the last.",
            "critical_failure": "Rex follows you home, still asking. You realise only later that you have been answering him out of habit.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Ask him a question back",
            "description": "Turn the tables on the quizmaster.",
            "critical_success": "Your question is so good Rex cannot answer and lets you keep the buzzer. The queue chants your name.",
            "success": "Rex gets stuck and has to admit the answer is on a card at home. The cashier claps slowly.",
            "mild_success": "Rex gets it, but with a pause long enough for everyone to notice. You enjoy that pause very much.",
            "mild_failure": "Rex answers instantly and then asks you ten more questions as revenge.",
            "failure": "You ask something you aren't sure of yourself and Rex corrects you gently, then at length.",
            "critical_failure": "Your question was based on a fact you remembered wrongly. Rex announces it on the shop loudspeaker.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"happiness": "+L", "stress": "+XS"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Give a very long, detailed answer",
            "key": "answer_in_full_with_footnotes",
            "description": "You didn't get a degree for nothing.",
            "critical_success": "Your answer is so complete that Rex asks you to be the show's expert, with pay, and the till workers take notes.",
            "success": "Correct, with context. Rex pays for your shopping and looks slightly afraid of you.",
            "mild_success": "You're right, eventually. The queue has aged.",
            "mild_failure": "You overthink it and answer a different question, very well.",
            "failure": "'My degree was in that,' you say, just before getting it wrong.",
            "critical_failure": "You get it so wrong that someone in the queue asks for your university's address.",
            "conditions": {"experiences": ["degree"]},
            "checks": {"intelligence": 1},
            "effects": {"money": "+S", "social": "+M"},
            "failure_effects": {"happiness": "-M"},
        },
    ],
}
