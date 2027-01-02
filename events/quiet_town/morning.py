# --- Story links (written by writer_tools.story_links: don't edit) ---
# Always books:
#   quiet_town_afternoon [quiet_town/afternoon.py]: any option (next day)
# --- End of story links ---

# The town goes quiet, part one of three. Everybody has gone but the character
# and the geese. Nobody ever explains it: keep it that way.

EVENT = {
    "id": "quiet_town_morning",
    "title": "The Town Goes Quiet",
    "description": "It's the quiet that wakes you. There's no traffic, no radio, no bins.\n\nEvery door on the street is open. There are cups of tea on the walls, still warm. A sprinkler is going round. There's nobody here: not next door, not at the shop, not anywhere.\n\nAt the end of the road a goose looks at you as if you're late.",
    "once": True,
    "weight": 6,
    "options": [
        {
            "label": "Knock on every door",
            "description": "Somebody must be in.",
            "critical_success": "Nobody's in, but in every house somebody has laid one extra place. You straighten the forks.",
            "success": "Nobody's in. The houses don't seem to mind you looking.",
            "mild_success": "Nobody's in. You wash up a few cups, for something to do.",
            "mild_failure": "Every door opens by itself, just before you knock.",
            "failure": "You call out, and it's a long time before you hear yourself.",
            "critical_failure": "One door's shut. You knock. From inside, very politely, somebody knocks back.",
            "effects": {"social": "+XS", "stress": "+XS"},
            "followup": {"event": "quiet_town_afternoon", "in_days": 1},
            "failure_followup": {"event": "quiet_town_afternoon", "in_days": 1},
        },
        {
            "label": "Walk down the middle of the road",
            "description": "When else will you be able to?",
            "critical_success": "You walk down the white line with your arms out. It's the best walk of your life, and it's only half past seven.",
            "success": "The traffic lights change for you, one after another, all the way down.",
            "mild_success": "You keep to the left, out of habit.",
            "mild_failure": "You wait at a red light for ten minutes. You can't say why.",
            "failure": "You hear footsteps that stop when you stop. They're yours, you decide.",
            "critical_failure": "Every curtain you pass is drawn by the time you look back.",
            "effects": {"happiness": "+S", "fitness": "+XS"},
            "followup": {"event": "quiet_town_afternoon", "in_days": 1},
            "failure_followup": {"event": "quiet_town_afternoon", "in_days": 1},
        },
        {
            "label": "Ask the goose",
            "description": "It seems to know something.",
            "critical_success": "It walks you to the bench, sits down beside you and looks at the empty town, for once, almost kindly.",
            "success": "It gives you a look that means 'you too, then', and moves over to make room.",
            "mild_success": "It doesn't say. But it doesn't walk off either.",
            "mild_failure": "It looks past you, at something just behind your shoulder. You don't turn round.",
            "failure": "It puts a wing to its beak.",
            "critical_failure": "It honks once. Nothing answers. You've never known nothing answer.",
            "checks": {"social": 1},
            "effects": {"happiness": "+XS", "stress": "-XS"},
            "standing": {"critical_success": {"geese": "+1"}},
            "followup": {"event": "quiet_town_afternoon", "in_days": 1},
            "failure_followup": {"event": "quiet_town_afternoon", "in_days": 1},
        },
        {
            "label": "Go back to bed",
            "description": "Perhaps it's a mistake. Perhaps it's Sunday.",
            "critical_success": "You sleep the way you did when you were six. When you wake it's still quiet, and you've stopped minding.",
            "success": "You sleep. It's very easy to sleep.",
            "mild_success": "You doze. The tea on the wall is still warm when you look.",
            "mild_failure": "You lie there listening for a car. You'd settle for a wasp.",
            "failure": "You dream that everybody's here and you're not.",
            "critical_failure": "You hear somebody downstairs put the kettle on. There's nobody downstairs. The kettle's hot.",
            "difficulty": "easy",
            "effects": {"health": "+S"},
            "followup": {"event": "quiet_town_afternoon", "in_days": 1},
            "failure_followup": {"event": "quiet_town_afternoon", "in_days": 1},
            "critical_failure_effects": {"stress": 40},
        },
    ],
}
