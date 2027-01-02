# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_date_museum_audio_guide [dating_disasters/after_date_museum_audio_guide.py]: share_the_audio_guide on a win (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The Audio Guide

EVENT = {
    "id": "date_museum_audio_guide",
    "stages": ["young_adult", "adult"],
    "conditions": {"partner": "single"},
    "title": "The Audio Guide",
    "description": (
        "Your date has picked the museum, which you think is classy. You each "
        "have an audio guide, and you quickly find that yours is on a different "
        "track from theirs. Yours is describing the exhibits in a slow, "
        "deeply disappointed voice.\n\n"
        "'Another vase,' it says. 'Of course it is.'"
    ),
    "options": [
        {
            "label": "Share the audio guide",
            "description": "Hold one earpiece each. Very close. Very romantic.",
            "critical_success": "You stand with your heads together, giggling at the guide's rude comments. By the gift shop your date has asked you out for a second museum.",
            "success": "You share the earpiece and the guide's rude comments. Your date laughs so much a guard comes to check on you both.",
            "mild_success": "Sharing is sweet, but the wire is short. You spend an hour bent at an angle, and it is still nice.",
            "mild_failure": "The wire tangles in a display case. A guard asks you to step away from the Bronze Age.",
            "failure": "The guide notices you are sharing and starts commenting on your date's shoes. Your date quietly puts them behind a pillar.",
            "critical_failure": "The guide announces, at full volume, that you are 'clearly on a first date and it is not going well'. A school group applauds.",
            "checks": {"social": 1, "happiness": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
        },
        {
            "label": "Make up your own tour",
            "description": "Ignore the guide. Be an expert on everything.",
            "critical_success": "Your invented history of the vase is so convincing that three strangers take notes. Your date is very impressed by your 'knowledge' and your nerve.",
            "success": "You tell a gloriously silly story about a Roman who lost his keys. Your date is charmed and a little suspicious.",
            "mild_success": "Your tour is half right, half nonsense, and entirely confident. Your date lets you have the nonsense.",
            "mild_failure": "A real historian overhears you and corrects the dates in a kind voice. Your date is trying very hard not to laugh.",
            "failure": "A guard takes your tour very seriously and asks to put it in the visitors' book. Your date says you are a very bad liar, fondly.",
            "critical_failure": "A curator hears your lecture and shows you to the door. You are escorted out past a vase you described as 'a bath for geese'.",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "family_tree_secrets"}]},
                    "critical_success": "You take your date to the Peg 'The Pie' Hargreaves room and tell them she's family. The curator confirms it. Your date has never been so impressed by a criminal.",
                    "success": "You tell them about your ancestor, Peg the pie thief, adding only a few car chases. Your date is charmed and a little protective of their cake.",
                    "mild_failure": "You mention your pie-thieving ancestor. Your date moves their bag to the other side.",
                    "failure": "A guard recognises the Hargreaves chin and asks you both to stay away from the café.",
                }
            ],
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
        },
        {
            "label": "Argue with the audio guide",
            "description": "It started it.",
            "critical_success": "The guide, to everyone's surprise, apologises. Your date, who has been listening in, says it is the most romantic thing they have seen a person do to a machine.",
            "success": "You win the argument on points. Your date records the highlights and promises to play them back at your wedding.",
            "mild_success": "You and the guide agree to stop arguing, for now, over a Victorian teapot. Your date asks if you are alright.",
            "mild_failure": "The guide sulks and plays only silence for the next twenty minutes. Your date feels very sorry for you.",
            "failure": "The guide tells you, in a gentle voice, that you have the posture of a coat rack. Your date writes this down.",
            "critical_failure": "You lose your temper and shout at a pair of headphones in front of the dinosaur room. A child films it.",
            "checks": {"stress": -1, "intelligence": 1},
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"social": "-M", "happiness": "-S"},
        },
        {
            "label": "Swap guides with your date",
            "description": "See what theirs is saying.",
            "critical_success": "Theirs is warm, encouraging and full of facts. Yours, in their ears, is saying it is 'no wonder they're single'. Your date laughs so hard they ask for your number.",
            "success": "Theirs gently praises your taste in history. Your date's guide has apparently been mean about you the whole time, and you both find this hilarious.",
            "mild_success": "Their guide is perfectly pleasant. You're glad for the swap, and a little bit jealous.",
            "mild_failure": "Their guide only talks about fish. You spend an hour in the wrong gallery.",
            "failure": "Their guide, on hearing your voice, switches off. Your date has to explain that it only works for one person.",
            "critical_failure": "You swap and both guides start arguing with each other. A guard escorts the whole conversation to the car park.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"happiness": "-S", "social": "-S"},
        },
    ],
}
