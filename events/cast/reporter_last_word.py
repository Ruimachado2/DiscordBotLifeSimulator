# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_cast_reporter_last_word [cast/after_cast_reporter_last_word.py]: shut_the_door on a loss (in 2 to 8 days), if its conditions hold
# --- End of story links ---

# The way to be rid of Gary, once he has started to lose heart.

EVENT = {
    "id": "cast_reporter_last_word",
    "title": "The Final Edition",
    "description": (
        "{reporter} the reporter is on your doorstep with a suitcase of notebooks. His "
        "editor wants the story by Friday or not at all.\n\n"
        "'Just say it,' he pleads. 'One little truth. Off the record. I promise the "
        "record is off.' The record light on his pocket is on."
    ),
    "conditions": {"cast": {"reporter": {"max": -1}}},
    "weight": 4,
    "options": [
        {
            "label": "Tell him the boring truth",
            "conduct": "honest",
            "description": "You made it up. All of it.",
            "critical_success": "For once he believes you. He thanks you, shakes your hand and retires to keep bees.",
            "success": "He reads your face for a long time, closes the notebook and goes.",
            "mild_success": "He is nearly convinced. He leaves, looking over his shoulder.",
            "mild_failure": "'Too boring to be true,' he says, and takes up his seat in your hedge.",
            "failure": "He hears only the word 'it' and wants to know what 'it' is.",
            "critical_failure": "He plays it backwards and finds a confession.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+S"},
            "sets": {"cast": {"reporter": "gone"}},
            "failure_sets": {"cast": {"reporter": "+1"}},
        },
        {
            "label": "Give him a bigger story",
            "conduct": "shifty",
            "description": "The lollipop lady runs the moon.",
            "critical_success": "He goes pale, grabs his coat and sprints off after the lollipop lady. You never see him again.",
            "success": "The lollipop theory takes him clean out of your life.",
            "mild_success": "He goes to check it out, and doesn't come back this week or the next.",
            "mild_failure": "He checks. The lollipop lady says you made it up. She is right.",
            "failure": "He combines both stories. You are now the heir to the lollipop.",
            "critical_failure": "The lollipop lady sends you the bill for harassment.",
            "text_variants": [
                {
                    "conditions": {"happened": [{"event": "war_arrival"}]},
                    "success": "You tell him what really happened in the street war. He reads his notes, goes pale and takes a job on a gardening magazine.",
                    "failure": "You tell him about the street war. He decides the whole thing was a cover-up for your royal birth.",
                }
            ],
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"money": "-S", "stress": "+S"},
            "sets": {"cast": {"reporter": "gone"}},
            "failure_sets": {"cast": {"reporter": "+1"}},
        },
        {
            "label": "Shut the door",
            "description": "Firmly.",
            "critical_success": "He takes the hint, and a biscuit, and is gone for good.",
            "success": "He waits an hour, gets cold and goes home to think.",
            "mild_success": "He posts questions through the letterbox, then gives up.",
            "mild_failure": "He posts questions through the letterbox until midnight.",
            "failure": "The door catches his foot. He calls it 'royal brutality'.",
            "critical_failure": "He sets up a tent on your lawn.",
            "checks": {"stress": -1},
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "critical_success_sets": {"cast": {"reporter": "gone"}},
        },
    ],
}
