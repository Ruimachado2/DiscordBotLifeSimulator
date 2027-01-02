# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   celeb_rock_legend_next_door [celebrity_encounters/rock_legend_next_door.py]: become_his_best_mate on a win (in 5 days)
# --- End of story links ---

# Follows "Become his best mate" in rock_legend_next_door.py.

EVENT = {
    "id": "celeb_rock_legend_gig",
    "title": "Grizzle's Saturday Gig",
    "description": (
        "Grizzle has booked the village hall for one night only and insisted you're on "
        "the list. The hall holds sixty. At least four hundred are outside, and one "
        "of them is a llama.\n\n"
        "'You're up after the interval,' says Grizzle, handing you a tambourine."
    ),
    "followup_only": True,
    "options": [
        {
            "label": "Play the tambourine",
            "description": "You've never played a tambourine. How hard can it be?",
            "critical_success": "You play the tambourine perfectly. The crowd chants your name and Grizzle makes you a member of the band for life, as a special honour.",
            "success": "You hit every beat, sort of, and the hall loves it. Somebody asks for your autograph.",
            "mild_success": "You're a little behind the music, but Grizzle says that's just 'jazz'.",
            "mild_failure": "The tambourine flies out of your hand and hits the drummer. The drummer forgives you after an hour.",
            "failure": "You drop it into the big drum and it takes four of the band's helpers to get it out.",
            "critical_failure": "You swing it too hard and it goes into the front row. The front row takes it personally.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"health": -15, "stress": "+M"},
        },
        {
            "label": "Sell the band's T-shirts",
            "key": "work_the_merch_table",
            "description": "T-shirts, badges and a very small toy llama.",
            "critical_success": "You sell out in an hour and Grizzle gives you a share. The llama is the best seller.",
            "success": "A busy night and a decent cut. Your voice is gone by the end.",
            "mild_success": "You make a bit of money, mostly selling badges to a man who bought four hundred of them already.",
            "mild_failure": "Somebody walks off with the money box. They leave a toy llama in its place.",
            "failure": "You give the wrong change to everyone. Everyone is very polite about it.",
            "critical_failure": "You sell the band's equipment to a man with a van. It's the first time that has happened at a village hall.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"money": "+M", "social": "+S"},
            "failure_effects": {"money": "-S", "stress": 20},
        },
        {
            "label": "Join the crowd at the back",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "wanted_sacred_llama"}]},
                    "success": "The llama is Bartholomew, out without the bike rack. He knows you. You dance for two hours side by side and he hums the choruses.",
                    "mild_success": "You know that llama. Bartholomew stands in front of you all night, crown and everything.",
                    "failure": "The llama is Bartholomew, and he remembers you. He spits in your pint during the first song.",
                    "critical_failure": "Bartholomew, who has met you before, steps on your foot on purpose. He does not apologise.",
                }
            ],
            "description": "It's best from the middle of everyone.",
            "critical_success": "Grizzle spots you from the stage and dedicates the next song to his best mate. The whole hall turns round to look.",
            "success": "You dance for two hours, sing every word and go home hoarse and happy.",
            "mild_success": "You enjoy it, though you spend most of the time stuck behind a very tall man in a hat.",
            "mild_failure": "The moving crowd pushes you out of the hall, across the car park and into the pub.",
            "failure": "You get a pint tipped over you in the first song and a dance move in the face in the second.",
            "critical_failure": "The llama steps on your foot. It does not apologise.",
            "checks": {"health": 1},
            "effects": {"happiness": "+M", "fitness": "+XS"},
            "failure_effects": {"health": "-S", "stress": "+S"},
        },
        {
            "label": "Stay home and listen through the wall",
            "description": "You can hear everything anyway.",
            "critical_success": "You hear the whole thing from the sofa, with a cup of tea, and then a note comes through your door that says 'We missed you. Next one's for you.'",
            "success": "A lovely, quiet night. You can hear every song, and you can sing along without anyone hearing.",
            "mild_success": "You hear the gig, then the encore, then the second encore, then the third.",
            "mild_failure": "The noise upsets a neighbour's cat and you spend the evening getting it out of your curtains.",
            "failure": "The whole street complains. It turns out it's your turn to deal with noise complaints.",
            "critical_failure": "Grizzle spots your lit window mid-song and dedicates 'Why Won't You Come Out' to you. All four hundred people wave.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
        },
    ],
}
