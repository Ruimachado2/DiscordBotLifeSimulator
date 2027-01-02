# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   ascent_night_with_bartholomew [humble_ascent/ascent_night_with_bartholomew.py]: any option (in 1 to 2 days)
# Always books:
#   ascent_the_sock [humble_ascent/ascent_the_sock.py]: any option (in 1 to 2 days), if its conditions hold
# --- End of story links ---

# The Humble Ascent, part four: a rival in humility.

EVENT = {
    "id": "ascent_sister_ottoline",
    "title": "Sister Ottoline Is Humbler",
    "description": "Sister Ottoline is also on the Humble Ascent, and she would like everyone to know how little that means to her.\n\n'I'm sure you'll beat me,' she says, at the top of her voice. 'I'm nobody. I'm LESS than nobody. Can you say that? I don't expect you can.'",
    "faction": "cult",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "after": [{"event": "ascent_night_with_bartholomew", "in_days": [1, 2]}],
    "conditions": {"form": "human", "flags": ["llama_follower"]},
    "options": [
        {
            "label": "Let her win",
            "description": "Agree that she's less than nobody, warmly.",
            "conduct": "kind",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "sets": {"flags": ["ascent_ally"]},
            "failure_sets": {"flags": ["ascent_sore"]},
            "critical_success": "Nobody has let her win before. She bursts into tears, tells you about her week and swears to stand by you.",
            "success": "She's surprised, then pleased, then quiet, which is new. You've made a friend of her.",
            "mild_success": "She suspects a trick, but takes a biscuit from you. That's a start.",
            "mild_failure": "She says you let her win to look good. It's hard to argue.",
            "failure": "You agree a bit too readily that she's nobody. She doesn't care for it.",
            "critical_failure": "'Yes, you're dreadful,' you say kindly. That was the wrong thing to say.",
        },
        {
            "label": "Out-humble her",
            "description": "Lower your eyes. Then lower them more.",
            "checks": {"intelligence": 1, "happiness": 1},
            "difficulty": "hard",
            "effects": {"happiness": "+L"},
            "failure_effects": {"social": "-M"},
            "failure_sets": {"flags": ["ascent_sore"]},
            "text_variants": [
                {
                    "conditions": {"flags": ["ascent_unremarkable"]},
                    "success": "You simply carry on being as dull as you were at the Trial. She can't match it, and goes off to practise.",
                },
                {
                    "conditions": {"flags": ["ascent_showy"]},
                    "success": "After your showy afternoon at the Trial, nobody expected this. You end up under the table, and she can't follow.",
                },
            ],
            "critical_success": "You say nothing at all, so well, that she gives up in a whisper. Her first time ever.",
            "success": "You're judged the humbler by some distance. She takes it quietly, for her.",
            "mild_success": "It's a draw, called on account of tea.",
            "mild_failure": "She out-mumbles you and tells everyone.",
            "failure": "You're caught looking pleased with your own modesty. She announces it from a chair.",
            "critical_failure": "You bow so low that you knock over the urn. She's humbler than you, and still dry, and won't forget it.",
        },
        {
            "label": "Ask her to help you practise",
            "description": "She's clearly the expert.",
            "checks": {"social": 1},
            "effects": {"intelligence": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "sets": {"flags": ["ascent_ally"]},
            "failure_sets": {"flags": ["ascent_sore"]},
            "critical_success": "She teaches you the Silent Shrug, which she's never shown a soul. You're a team now.",
            "success": "She takes you through forty ways of saying 'oh, don't mind me'. You part as allies.",
            "mild_success": "Most of the lesson is about her, but she means well by the end of it.",
            "mild_failure": "She charges you a whole afternoon and then says you're hopeless.",
            "failure": "She decides you're trying to steal her tricks.",
            "critical_failure": "You get one of her own shrugs better than she does. That's war, very quietly.",
        },
        {
            "label": "Tell her to keep it down",
            "description": "Somebody has to.",
            "conduct": "honest",
            "checks": {"social": 1},
            "difficulty": "easy",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "choice_sets": {"flags": ["ascent_sore"]},
            "critical_success": "The whole hall breathes out. You're thanked in private by several people, though never by her.",
            "success": "She stops at once, mouth open. It's lovely and quiet, and she's not speaking to you.",
            "mild_success": "She keeps it down to a loud whisper, aimed at you.",
            "mild_failure": "She says she has never been so quiet in her life, for nine minutes.",
            "failure": "She forgives you, at length, in front of everybody.",
            "critical_failure": "She stands on a chair to tell the hall how quietly she's taking it.",
        },
    ],
}
