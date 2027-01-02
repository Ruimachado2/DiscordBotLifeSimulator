# --- Story links (written by writer_tools.story_links: don't edit) ---
# Always books:
#   school_priya_engraved_spoon [school/priya_engraved_spoon.py]: any option (in 50 to 110 days)
# --- End of story links ---

# The Egg and Spoon Final

EVENT = {
    "id": "school_egg_and_spoon_final",
    "stages": ["teen"],
    "title": "The Egg and Spoon Final",
    "description": (
        "It is Sports Day and you have somehow reached the final of the egg "
        "and spoon. Your opponent is Priya, who has trained. She has her own "
        "spoon. It is engraved.\n\n"
        "The egg is hard-boiled, which feels like cheating, but only for you."
    ),
    "options": [
        {
            "label": "Walk very, very slowly",
            "description": "Slow and careful wins.",
            "critical_success": "Priya's egg wobbles and falls. You walk over the line slowly, with the crowd chanting your name.",
            "success": "You only just win, mostly by not falling over.",
            "mild_success": "You come second, with your egg intact. People call it 'a moral victory'.",
            "mild_failure": "You are so slow that the next race begins while you are still on the track.",
            "failure": "The egg rolls off at the halfway mark. You watch it go.",
            "critical_failure": "A gust of wind carries the egg across the field. You chase it into the long jump pit.",
            "checks": {"fitness": 1, "intelligence": 1},
            "effects": {"happiness": "+M", "fitness": "+XS"},
        },
        {
            "label": "Run for it",
            "description": "Forget about falling over.",
            "critical_success": "The egg stays glued to the spoon and you cross the line first. A world record, locally.",
            "success": "You sprint, the egg bounces and somehow stays. You win to wild cheers.",
            "mild_success": "You lose the egg twice but pick it up each time, and finish somewhere in the middle.",
            "mild_failure": "The egg goes flying. It lands on a teacher's lap.",
            "failure": "You trip over your own feet, the egg and the finish tape.",
            "critical_failure": "The egg hits the head teacher's hat. You are disqualified and handed a sticker.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+S", "stress": "+S"},
        },
        {
            "label": "Befriend Priya",
            "description": "Maybe she'll slow down.",
            "critical_success": "You and Priya agree to cross the line together. The whole crowd cries. Even the sports teacher.",
            "success": "You chat, and Priya laughs so hard she nearly drops her egg. You both finish happy.",
            "mild_success": "You become friendly rivals, which is more than most.",
            "mild_failure": "Priya says she doesn't talk during a race. It's quite scary.",
            "failure": "Priya gives you a very scary look. You trip first.",
            "critical_failure": "You offer her a sweet. She says it's a bribe and reports you.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "stress": "-XS"},
        },
        {
            "label": "Eat the egg",
            "description": "It is only a hard-boiled egg.",
            "critical_success": "You finish the egg in three bites, and the crowd goes wild. You win 'best protest' and a medal.",
            "success": "You eat the egg dramatically. Priya looks impressed and slightly worried.",
            "mild_success": "You eat the egg and get a lot of confused applause.",
            "mild_failure": "The egg is hard and dry, and you cough through the whole next race.",
            "failure": "You are disqualified and given a strongly worded sheet of paper.",
            "critical_failure": "The egg was a raw one, mixed up with the others. Nobody speaks of it again.",
            "checks": {"health": 1},
            "effects": {"happiness": "+S", "social": "+S", "health": "-XS"},
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "sport_sentient_egg_race",
                                "option": "help_the_egg_escape",
                                "outcome": "win",
                            }
                        ]
                    },
                    "success": "You check first that this one can't talk, after helping the last one escape. Priya looks impressed and slightly worried.",
                    "mild_success": "Somewhere outside, a small voice says 'traitor'. You eat it anyway, slowly.",
                    "failure": "The egg you freed reports you to the judges. You are disqualified and given a strongly worded sheet of paper.",
                }
            ],
            "critical_failure_effects": {"health": -20},
        },
    ],
}
