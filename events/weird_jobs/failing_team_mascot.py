# The Mascot of Defeat

EVENT = {
    "id": "job_failing_mascot",
    "min_age": 16,
    "max_age": 100,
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
            "success": (
                "Your dance is so passionate the players are moved to tears. "
                "They score their first goal in three years. The crowd "
                "carries you around the pitch. The turnip head falls off. "
                "Nobody cares."
            ),
            "failure": (
                "You trip over your own roots, roll down the stands and "
                "knock the referee into the river. The Turnips are "
                "penalised. Somehow it's 49 losses now."
            ),
            "checks": {"health": 1, "happiness": 1},
            "effects": {"happiness": 10, "social": 8}
        },
        {
            "label": "Start a fight with their mascot",
            "description": "Their giant foam eagle has it coming.",
            "success": (
                "After a dramatic slow-motion foam battle, the eagle "
                "surrenders. Your victory is the only win the club has had "
                "all season. They put your picture on the scarves."
            ),
            "failure": (
                "The eagle turns out to be a retired wrestling champion. "
                "You spend the second half stuck upside-down in a bin "
                "while the crowd chants 'BIN TURNIP'. It catches on."
            ),
            "checks": {"health": 1},
            "effects": {"social": 10, "happiness": 6, "stress": -4}
        },
        {
            "label": "Secretly coach the team",
            "description": "Whisper tactics through the turnip mouth.",
            "success": (
                "Your tactic ('kick it towards the other goal') is "
                "revolutionary for this team. They draw 0-0 and the town "
                "holds a parade."
            ),
            "failure": (
                "The players can't hear you through the foam and think the "
                "turnip is cursing them. Two of them quit and join a "
                "knitting circle."
            ),
            "checks": {"intelligence": 1},
            "effects": {"intelligence": 6, "social": 5, "money": 4}
        },
        {
            "label": "Hide inside the costume",
            "description": "Just sit. Be turnip. Wait it out.",
            "success": (
                "You sit perfectly still for 90 minutes. Fans assume you "
                "are a statue and leave flowers. You get paid and feel "
                "strangely at peace."
            ),
            "failure": (
                "You fall asleep in the soup-scented darkness. You wake up "
                "at 3 a.m. locked in the empty stadium, and the floodlights "
                "are on a timer that just went off."
            ),
            "checks": {"stress": -1},
            "effects": {"stress": -8, "money": 5}
        }
    ]
}
