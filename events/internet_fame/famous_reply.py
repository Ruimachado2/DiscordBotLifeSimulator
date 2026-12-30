# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_net_famous_reply [internet_fame/after_net_famous_reply.py]: delete_the_app_for_a_week on a loss (in 2 to 8 days)
#   after_net_famous_reply_well [internet_fame/after_net_famous_reply_well.py]: delete_the_app_for_a_week on a win (in 2 to 8 days)
# --- End of story links ---

# Replied To by a Celebrity

EVENT = {
    "id": "net_famous_reply",
    "stages": ["teen", "young_adult"],
    "title": "Replied To by a Celebrity",
    "description": (
        "You left a comment under a post by Dazzle Moonbeam, the most "
        "famous pop star on the planet, saying her new song 'sounds like a "
        "kettle having a breakdown'.\n\n"
        "She's replied. With one word: 'Explain.' Forty million people are now waiting for your answer."
    ),
    "options": [
        {
            "label": "Explain, in detail",
            "description": "You stand by the kettle.",
            "critical_success": "Your reply is so funny and fair that Dazzle remixes the song with a real kettle and credits you. It goes to number one.",
            "success": "Your breakdown of the kettle comparison wins the internet. Dazzle replies 'fair'. You're famous for a week.",
            "mild_success": "Half her fans agree, half want your address. Dazzle likes your reply, which is either good or a threat.",
            "mild_failure": "Your explanation is mostly kettle facts. Nobody asked for kettle facts.",
            "failure": "Her fans find your school photo, your old posts and your mum's cake shop reviews. All of it is mocked.",
            "critical_failure": "Dazzle writes a whole new song about you called 'Kettle Kid'. It's a hit. You are the villain in its video.",
            "checks": {"social": 1, "intelligence": 1},
            "difficulty": "hard",
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "failure_sets": {"flags": ["mood_humiliated"]},
        },
        {
            "label": "Reply with a kettle emoji",
            "description": "Iconic. Mysterious. Unbothered.",
            "critical_success": "The kettle emoji becomes the internet's symbol of honesty. Dazzle sends you a signed kettle.",
            "success": "The internet loves your confidence. A thousand people change their profile pictures to kettles.",
            "mild_success": "Some people find it funny. Dazzle doesn't reply. That's probably for the best.",
            "mild_failure": "Nobody gets it. The top reply is 'is that a bin'.",
            "failure": "Your reply is called 'disrespectful to kettles'. A kettle appreciation group demands an apology.",
            "critical_failure": "Dazzle's fans post kettle emojis on every one of your posts for the next three years.",
            "checks": {"happiness": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "sets": {"flags": ["mood_meme"]},
        },
        {
            "label": "Say your account was hacked",
            "description": "By a music critic. A small one.",
            "critical_success": "The internet decides the 'hacker' is a legend and spends a week trying to find them. You're in the clear and quite enjoying it.",
            "success": "Everyone believes you. The hacker becomes a minor celebrity. You stay anonymous.",
            "mild_success": "Most people believe you. Your mum doesn't. Your mum knows.",
            "mild_failure": "A screenshot of you typing it on the bus surfaces. Nobody knows who took it.",
            "failure": "The internet proves it was you in eleven minutes. 'Hacked' trends with your name.",
            "critical_failure": "The police take the hacking claim seriously and come round to investigate. You have to confess to two officers and a kettle.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S", "social": "-S"},
        },
        {
            "label": "Delete the app for a week",
            "description": "It'll blow over. It always blows over.",
            "critical_success": "You go outside, discover nature and come back to find Dazzle has released a kettle-themed album thanking 'the honest one'.",
            "success": "A peaceful week without the internet. By the time you return, everyone's arguing about something else.",
            "mild_success": "It mostly blows over. Some people still say 'click' at you in the corridor.",
            "mild_failure": "You last two days before checking. 9,000 notifications. You put the phone in the freezer.",
            "failure": "Your friends screenshot everything and send it to you by text instead.",
            "critical_failure": "Dazzle mentions you in a TV interview. Your gran sees it. Your gran tells everyone.",
            "effects": {"stress": "-M", "happiness": "+S"},
        },
    ],
}
