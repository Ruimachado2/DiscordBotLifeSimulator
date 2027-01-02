# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_job_failing_mascot [weird_jobs/after_job_failing_mascot.py]: secretly_coach_the_team on a win (in 2 to 8 days)
#   after_job_failing_mascot_badly [weird_jobs/after_job_failing_mascot_badly.py]: secretly_coach_the_team on a loss (in 2 to 8 days)
# --- End of story links ---

# The Mascot of Defeat

EVENT = {
    "id": "job_failing_mascot",
    "title": "The Mascot of Defeat",
    "description": (
        "The Grimsby-on-Mud Damp Turnips have lost 47 matches in a row. "
        "They need a new mascot, and you are the only applicant who "
        "showed up.\n\n"
        "The costume is a two-metre foam turnip that smells of old soup. "
        "Tonight they play the top of the league. The crowd is already "
        "booing, and the match hasn't started."
    ),
    "options": [
        {
            "label": "Do an inspirational dance",
            "description": "Shake those foam leaves with purpose.",
            "critical_success": "Your dance is so moving the Turnips beat the top of the league 6-0. The players carry you off on their shoulders and the club renames itself the Mighty Turnips.",
            "success": (
                "Your dance is so passionate the players are moved to tears. "
                "They score their first goal in three years. The crowd "
                "carries you around the pitch. The turnip head falls off. "
                "Nobody cares."
            ),
            "mild_success": "Your dance inspires one player, who scores a stunning goal. In the wrong net. It's still the most exciting thing the club has seen in years.",
            "mild_failure": "You hurt your leg on the first leaf-shake and spend the rest of the match leaning against the fence, in a very dignified way.",
            "failure": (
                "You trip over your own roots, roll down the stands and "
                "knock the referee into the river. The Turnips are "
                "penalised. Somehow it's 49 losses now."
            ),
            "critical_failure": "Your dance is so frantic you set off the stadium sprinklers. The pitch floods, the match is abandoned and the Turnips somehow lose 3-0 anyway.",
            "checks": {"health": 1, "happiness": 1},
            "effects": {"happiness": "+L", "social": "+M"},
        },
        {
            "label": "Start a fight with their mascot",
            "description": "Their giant foam eagle deserves it.",
            "critical_success": "You defeat the foam eagle with a flying turnip elbow. The crowd invades the pitch to carry you off, and the eagle asks for your autograph.",
            "success": (
                "After a dramatic slow-motion foam battle, the eagle "
                "surrenders. Your victory is the only win the club has had "
                "all season. They put your picture on the scarves."
            ),
            "mild_success": "You win the foam battle, but your costume rips open and the whole stadium now knows exactly who the turnip is.",
            "mild_failure": "The fight ends in a draw when you both get wedged in the players' tunnel. The groundskeeper frees you at half-time, to polite applause.",
            "failure": (
                "The eagle turns out to be a retired wrestling champion. "
                "You spend the second half stuck upside-down in a bin "
                "while the crowd chants 'BIN TURNIP'. It catches on."
            ),
            "critical_failure": "The eagle throws you clean into the away end. Their fans crowd-surf you back. Both sets of fans boo you, which is a first for the stadium.",
            "checks": {"health": 1},
            "effects": {"social": "+L", "happiness": "+M", "stress": "-S"},
            "critical_failure_effects": {"health": -35},
        },
        {
            "label": "Secretly coach the team",
            "description": "Whisper tactics through the turnip mouth.",
            "critical_success": "Your tactics are so good the Turnips win, the manager resigns in your favour and your whispered team talks become a bestselling coaching book.",
            "success": (
                "Your tactic ('kick it towards the other goal') is "
                "revolutionary for this team. They draw 0-0 and the town "
                "holds a parade."
            ),
            "mild_success": "Your tactics work for exactly one half. The Turnips lose 2-1, but it's their closest match in years and the fans sing your name, wrongly.",
            "mild_failure": "The players follow your advice, but mishear 'pass' as 'pause'. They all stand very still. The opposition scores, politely.",
            "failure": (
                "The players can't hear you through the foam and think the "
                "turnip is cursing them. Two of them quit and join a "
                "knitting circle."
            ),
            "critical_failure": "The referee hears the turnip shouting and sends you off. Without their mascot, the Turnips lose so badly that they're moved down into a new league invented just for them.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+M", "social": "+S", "money": "+XS"},
            "text_variants": [
                {
                    "conditions": {
                        "flags": [
                            "item_season_ticket",
                        ],
                    },
                    "success": "You've studied the game from your season ticket seat, mostly between pies. Your tactics are sound, for once. The Turnips draw.",
                    "mild_success": "All those matches you watched help. They get a corner, their first since spring.",
                    "failure": "You coach them like your own team. They lose like your own team.",
                },
            ],
        },
        {
            "label": "Hide inside the costume",
            "description": "Just sit. Be turnip. Wait it out.",
            "critical_success": "You sit so still for 90 minutes that a monk in the crowd asks to learn from you. You get paid, plus extra for being so calm.",
            "success": (
                "You sit perfectly still for 90 minutes. Fans assume you "
                "are a statue and leave flowers. You get paid and feel "
                "strangely at peace."
            ),
            "mild_success": "You sit peacefully until a pigeon nests on your head. You get paid, but the pigeon comes home with you.",
            "mild_failure": "A small child spends the whole match poking you with a flag. You stay still, but your inner peace does not.",
            "failure": (
                "You fall asleep in the soup-scented darkness. You wake up "
                "at 3 a.m. locked in the empty stadium, and the floodlights "
                "are on a timer that just went off."
            ),
            "critical_failure": "The groundskeeper mistakes you for a giant vegetable and tries to compost you. You spend the night in a skip, arguing with a fox.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M", "money": "+XS"},
        },
    ],
}
