# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_celeb_cliff_top_influencer [celebrity_encounters/after_celeb_cliff_top_influencer.py]: tell_her_to_come_away_from_the_edge on a loss (in 2 to 8 days)
# --- End of story links ---

# Content on the Cliff

EVENT = {
    "id": "celeb_cliff_top_influencer",
    "title": "Content on the Cliff",
    "description": (
        "Twinkle Bramblewick, who has eleven million followers and sells scented candles, stops you on the seafront.\n\n'Babe, you have the perfect face for my video.' The video is being filmed on the edge of a crumbling cliff, at sunset, in a strong wind. She has a ring-shaped lamp and no sense of danger at all."
    ),
    "stages": ["teen", "young_adult"],
    "options": [
        {
            "label": "Do the cliff-edge pose",
            "description": "One step back for the perfect angle.",
            "critical_success": "The video is amazing. The whole world watches it and three companies send you free trainers you'll never wear.",
            "success": "The video gets millions of views. Strangers in the chip shop know your face for two weeks.",
            "mild_success": "The video does well, though a seagull gets into every shot and most of the comments are about it.",
            "mild_failure": "The wind takes your hat, your pride and her lamp. The video is just you screaming.",
            "failure": "The edge crumbles and you slide twenty feet down onto a ledge full of very cross gulls.",
            "critical_failure": "You step back for a better angle. There is no more back. The video is never posted.",
            "checks": {"fitness": 1, "social": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M", "stress": "+S"},
            "failure_effects": {"health": -30},
            "sets": {"flags": ["mood_viral"]},
            "deadly": "Stepped back for a better selfie angle",
        },
        {
            "label": "Film it from the car park",
            "description": "Somebody has to hold the camera.",
            "critical_success": "Your camera work is so good that Twinkle hires you as her director. You get paid to stand safely in car parks.",
            "success": "You get a lovely shot. Twinkle tags you in it and you gain a few thousand followers.",
            "mild_success": "The shot's not quite straight, but Twinkle calls it 'art' and posts it anyway.",
            "mild_failure": "You forget to press record. Twinkle has to do it eleven more times and blames you each time.",
            "failure": "You drop her phone into the sea. Her followers are told about you, in detail.",
            "critical_failure": "You livestream the whole thing upside down with your own face in the corner, eating chips. It becomes a meme. You are the meme.",
            "checks": {"intelligence": 1},
            "difficulty": "easy",
            "effects": {"social": "+M", "happiness": "+S"},
            "critical_failure_effects": {"social": -15},
            "failure_sets": {"flags": ["mood_humiliated"]},
            "money_lost": {"failure": "-S"},
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Tell her to come away from the edge",
            "description": "Someone's got to be the grown-up.",
            "critical_success": "She listens, cries, thanks you, and posts a heartfelt video about cliff safety. You're made the face of the coastguard's new campaign.",
            "success": "She grumbles but steps back. Later she sends you a free candle that smells of 'common sense'.",
            "mild_success": "She steps back half a step, which is half as dangerous. Progress.",
            "mild_failure": "She says you're spoiling the fun and all eleven million of her followers agree.",
            "failure": "Her followers decide you're a bad person. For a day everyone online says nasty things about you.",
            "critical_failure": "While you're lecturing her, the cliff collapses under you, not her. She films it. It's her most popular video ever.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+M", "stress": "-S"},
        },
        {
            "label": "Sell her a candle of your own",
            "conduct": "selfish",
            "description": "It's a candle in a jam jar. Business is business.",
            "critical_success": "She loves it so much she launches 'Jam Jar Glow' with you as partner. Your face is on the label in every shop.",
            "success": "She buys a dozen and mentions you in her story. Orders come flooding in.",
            "mild_success": "She buys one, out of pity, but she does buy one.",
            "mild_failure": "The candle won't light in the wind. Then it all catches fire at once. You both lose an eyebrow.",
            "failure": "She already sells that exact candle. Her lawyers are in touch by teatime.",
            "critical_failure": "The candle sets her lamp on fire and the lamp sets the bushes on the cliff on fire. The fire brigade send you the bill.",
            "conditions": {"money": {"min": 10}},
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+M", "happiness": "+S", "stress": "+S"},
            "failure_effects": {"money": "-S"},
        },
    ],
}
