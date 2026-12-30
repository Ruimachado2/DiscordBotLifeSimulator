# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   fitness_lycra_club_ride [fitness/lycra_club_ride.py]: join_the_main_group on a win (in 2 to 8 days)
# --- End of story links ---

# Follows fitness_lycra_club_ride, when "join_the_main_group" went well.

EVENT = {
    "id": "after_fitness_lycra_club_ride_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "fitness_lycra_club_ride",
        "option": "join_the_main_group",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Keith Wants a Route",
    "description": "You rode out with the main group and made it home in one piece, and Big Keith has been thinking about you ever since. He has handed you a map and a highlighter: **next Sunday, you're planning the route**.",
    "options": [
        {
            "label": "Plan a gentle café loop",
            "description": "Flat roads and frequent cake.",
            "critical_success": "It's voted the finest ride in club history, and three Keiths weep over a lemon drizzle.",
            "success": "Flat, sunny and full of cake. You are very popular.",
            "mild_success": "A nice ride, though one man mutters about hills.",
            "mild_failure": "The cafe is shut and the mood turns.",
            "failure": "You route them through a sewage works on a hot day.",
            "critical_failure": "The 'flat' road is a ford. Big Keith emerges with weed on his helmet and doesn't speak.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
        },
        {
            "label": "Pick the biggest hill",
            "description": "Show them what you're made of.",
            "critical_success": "You reach the top first and Keith presents you with his own lucky water bottle.",
            "success": "Everyone suffers, everyone loves it, and you're one of them now.",
            "mild_success": "You walk the last bit, but so does Keith.",
            "mild_failure": "The club climbs it. You watch from halfway.",
            "failure": "Your chain comes off at the steepest point and you freewheel backwards.",
            "critical_failure": "You topple into a hedge in slow motion in front of the entire club.",
            "effects": {"fitness": "+L"},
            "failure_effects": {"health": "-S", "stress": "+S"},
            "checks": {"fitness": 1},
        },
        {
            "label": "Hand the map back",
            "description": "Say you'd rather just follow along.",
            "critical_success": "Keith is so moved by your humility that he buys the whole club's breakfast, yours first.",
            "success": "Keith nods and you have an easy, happy ride at the back.",
            "mild_success": "Someone else plans it, badly, and nobody blames you.",
            "mild_failure": "Keith looks hurt and rides beside you explaining why.",
            "failure": "The other planner gets everyone lost for five hours, and it's somehow your fault.",
            "critical_failure": "Keith takes it as an insult to the club and you're demoted to carrying the spare inner tubes.",
            "effects": {"stress": "-S", "fitness": "+S"},
            "failure_effects": {"social": "-S"},
        },
    ],
}
