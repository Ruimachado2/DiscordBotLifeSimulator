# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   friend_wobbles_invoice [friends/wobbles_invoice.py]: pay_him_in_imaginary_money on a loss (in 3 to 9 days)
# --- End of story links ---

# The Imaginary Friend Returns

EVENT = {
    "id": "friend_imaginary_returns",
    "stages": ["young_adult", "adult"],
    "once": True,
    "title": "The Imaginary Friend Returns",
    "description": (
        "Your childhood imaginary friend, Captain Wobbles, has turned up "
        "on your doorstep. He's older now, has a mortgage, and nobody else "
        "can see him.\n\n"
        "He says you abandoned him at the age of seven and would like back "
        "pay for years of loyal imaginary service."
    ),
    "options": [
        {
            "label": "Pay him in imaginary money",
            "description": "Fair's fair.",
            "critical_success": "Captain Wobbles accepts a cheque for a billion imaginary pounds and retires to an imaginary yacht. He sends imaginary postcards.",
            "success": "He takes the imaginary money and leaves happy. You feel lighter, and slightly less sane.",
            "mild_success": "He accepts, but asks for an imaginary receipt. It takes all afternoon.",
            "mild_failure": "He says imaginary money has been hit by imaginary inflation. He wants imaginary interest.",
            "failure": "He's insulted and stays in your spare room out of spite. You keep tripping over nothing.",
            "critical_failure": "He takes you to an imaginary court. You lose. The fines are imaginary but the stress is real.",
            "checks": {"intelligence": 1, "happiness": 1},
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"stress": "+M"},
        },
        {
            "label": "Introduce him to your friends",
            "text_variants": [
                {
                    "conditions": {"flags": ["best_friend"]},
                    "success": "{friend} pours an extra drink for the empty chair without being asked. It's oddly lovely.",
                    "failure": "{friend} leads the gentle intervention. Captain Wobbles asks who the new favourite is.",
                }
            ],
            "description": "Maybe they can see him if they squint.",
            "critical_success": "Your friends play along so well that Captain Wobbles becomes part of the group. He's the funniest one, somehow.",
            "success": "Your mates are confused but warm. They pour an extra drink for the empty chair. It's oddly lovely.",
            "mild_success": "Your friends think it's a joke, and laugh. Captain Wobbles thinks they're laughing at him and sulks.",
            "mild_failure": "Your friends exchange worried looks and start texting each other about you in front of you.",
            "failure": "Your friends sit you down for a serious, gentle talk about your health. Captain Wobbles joins in and takes notes.",
            "critical_failure": "Your friends can't see him. Your nan can't either, but she's very upset you never told her about him.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Pretend you can't see him either",
            "conduct": "selfish",
            "description": "Look straight through him.",
            "critical_success": "It works so well that Captain Wobbles starts to believe he isn't real, and fades away peacefully, waving.",
            "success": "He gives up after a week and goes to haunt your cousin instead. Peace at last.",
            "mild_success": "He leaves, but keeps popping up in the corner of photos.",
            "mild_failure": "You blink at the wrong moment. He knows you can see him, and he's hurt.",
            "failure": "He follows you to work and whispers spoilers for everything you're watching.",
            "critical_failure": "He moves in, hires an imaginary lawyer and claims that your bedroom is his by law.",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "failure": "He follows you everywhere and whispers spoilers for everything you're watching.",
                }
            ],
            "checks": {"stress": -1},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
        },
        {
            "label": "Go on one last adventure",
            "description": "Like old times. To the top of the big tree!",
            "critical_success": "You climb the big tree together and see the whole town at sunset. Captain Wobbles says goodbye properly. You both cry.",
            "success": "A glorious day of pretend pirates in the park. You haven't laughed like that since you were seven.",
            "mild_success": "You have a nice time, but people keep staring at the grown-up sword-fighting nothing.",
            "mild_failure": "Halfway up the big tree you remember you're not seven. Getting down takes three hours.",
            "failure": "The branch that held you at seven does not hold you now.",
            "critical_failure": "You reach the very top of the big tree, the Captain shouts 'jump!', and old habits die hard.",
            "checks": {"fitness": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+XL", "stress": "-M"},
            "failure_effects": {"health": -30},
            "deadly": "Fell out of the big tree on one last adventure with an imaginary friend",
        },
    ],
}
