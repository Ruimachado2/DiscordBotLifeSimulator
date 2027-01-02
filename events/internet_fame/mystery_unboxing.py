# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_net_mystery_unboxing [internet_fame/after_net_mystery_unboxing.py]: post_it_back_unopened on a loss (in 2 to 8 days)
#   after_net_mystery_unboxing_well [internet_fame/after_net_mystery_unboxing_well.py]: post_it_back_unopened on a win (in 2 to 8 days)
# --- End of story links ---

# The Mystery Box Unboxing

EVENT = {
    "id": "net_mystery_unboxing",
    "stages": ["teen", "young_adult", "adult"],
    "title": "The Mystery Box Unboxing",
    "description": (
        "A mysterious box arrived with no return address. It's humming. It's warm. Someone's written 'DO NOT UNBOX ON CAMERA' on it in shaky capital letters.\n\nUnboxing videos are the most popular thing on the internet right now. Your phone is fully charged."
    ),
    "options": [
        {
            "label": "Unbox it live",
            "description": "Whatever's in there, the audience deserves to see it.",
            "critical_success": "Inside is a tiny, polite dragon who waves at the camera. Twenty million views. The dragon gets a sponsorship deal and insists on splitting it with you.",
            "success": "It's a box of singing teaspoons. Strange, lovely and hugely viral.",
            "mild_success": "It's a box of very angry glitter. Decent views, and glitter in your life forever.",
            "mild_failure": "It's a smaller box. Inside that is a smaller box. You're on box nine when your viewers leave.",
            "failure": "It's a wasps' nest. A big one. A very, very awake one. The stream ends in screaming.",
            "critical_failure": "The box contained bees, and the bees had plans. They now own your home. The stream is still running. They've learnt to use it.",
            "checks": {"health": 1, "stress": -1},
            "difficulty": "hard",
            "effects": {"social": "+L", "money": "+S", "happiness": "+M"},
            "failure_effects": {"health": -25},
            "deadly": "Unboxed a mystery parcel live; the parcel unboxed them",
            "sets": {"flags": ["mood_viral"]},
        },
        {
            "label": "Open it off camera first",
            "description": "Check it, then decide.",
            "critical_success": "It's a gold watch and a note: 'For the only one sensible enough to check first.' You never find out who sent it.",
            "success": "It's a lovely scarf from a distant aunt. You post a sweet thank-you video instead.",
            "mild_success": "It's an old cassette tape of someone humming. You keep it. You're not sure why.",
            "mild_failure": "It's a pair of very used socks. You'll never know why.",
            "failure": "It's an angry hamster who's been in there too long. It bites. It's fair.",
            "critical_failure": "It's a box of spiders who've been waiting for their moment. You move out for a week.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"health": "-S", "stress": "+S"},
        },
        {
            "label": "Post it back unopened",
            "description": "Return to sender. Whoever that is.",
            "critical_success": "The box comes back a week later with a thank-you card and a cake. The cake is also humming, but in a nice way.",
            "success": "Off it goes. Peace returns to your hallway.",
            "mild_success": "You post it, and it costs you a fortune because it's 'technically alive'.",
            "mild_failure": "The post office won't take it. They've seen this box before.",
            "failure": "It comes back the next day with your name on it in bigger capital letters.",
            "critical_failure": "The post office explodes slightly. Everyone's fine. It was the box.",
            "money_lost": {"mild_success": "-S"},
            "effects": {"stress": "-S"},
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "admin_postal_redirect_mix_up"}]},
                    "success": "You address it to Dennis Pocock of Hull. He'll know what to do with it. He always does.",
                    "failure": "It comes back from Hull with a note: 'Not mine, love. D.' Your name is now on it in bigger capital letters.",
                },
            ],
        },
        {
            "label": "Make a mystery-box conspiracy video",
            "description": "Don't open it. Guess what it is.",
            "critical_success": "Your theory video gets millions of views and a documentary deal. You never open the box. It's better that way.",
            "success": "Forty minutes of wild guesses and a board full of red string. People love it.",
            "mild_success": "Decent views, though the top comment is just 'open the box'.",
            "mild_failure": "Your theories are so wild that people think the box made the video.",
            "failure": "A rival opens their own identical box on camera and gets all the views.",
            "critical_failure": "The box hums along to the background music of your video. Then it applauds. You leave the country briefly.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "money_gained": {"critical_success": "+M"},
        },
    ],
}
