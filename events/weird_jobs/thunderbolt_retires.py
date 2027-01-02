# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   job_snail_trainer [weird_jobs/snail_trainer.py]: any option on a win (in 8 to 18 days)
# --- End of story links ---

# Thunderbolt the racing snail, again (job_snail_trainer).

EVENT = {
    "id": "job_thunderbolt_retires",
    "title": "Thunderbolt Is Retiring",
    "description": "The colonel has written. Thunderbolt is retiring, and there's to be a dinner in his honour.\n\nThe colonel says the old champion has been 'looking at the door' ever since you left. It's been a very long look.",
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "once": True,
    "after": [
        {
            "event": "job_snail_trainer",
            "option": "a_strict_training_montage",
            "outcome": "win",
            "in_days": [
                8,
                18,
            ],
        },
        {
            "event": "job_snail_trainer",
            "option": "believe_in_him",
            "outcome": "win",
            "in_days": [
                8,
                18,
            ],
        },
        {
            "event": "job_snail_trainer",
            "option": "give_him_a_tiny_turbo_shell",
            "outcome": "win",
            "in_days": [
                8,
                18,
            ],
        },
    ],
    "options": [
        {
            "label": "Give the toast",
            "description": "Raise a lettuce leaf to him.",
            "critical_success": "Everyone cries. The colonel gives you Thunderbolt's winnings, which he has been saving in a sock.",
            "success": "A lovely toast. Thunderbolt sticks out both eyes, which is how he claps.",
            "mild_success": "You do fine, though you call him Lightning once.",
            "mild_failure": "The toast goes on so long that Thunderbolt leaves, eventually.",
            "failure": "You cry into his lettuce.",
            "critical_failure": "You set your napkin down on the guest of honour.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+M",
                "money": "+S",
            },
            "failure_effects": {
                "happiness": "-S",
            },
        },
        {
            "label": "Talk him into one last race",
            "description": "He's still got it. He's a snail.",
            "critical_success": "One last Derby, and he wins by the length of one shell. The whole county weeps and the prize money is yours to share.",
            "success": "He wins. He retires again, properly this time.",
            "mild_success": "He comes a proud third.",
            "mild_failure": "He gets halfway and stops for a lie down.",
            "failure": "He goes into his shell and won't discuss it.",
            "critical_failure": "He wins, then eats the colonel's prize marrow just to be nasty.",
            "checks": {
                "intelligence": 1,
            },
            "effects": {
                "money": "+M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+XS",
            },
        },
        {
            "label": "Offer to take him home",
            "description": "A quiet retirement, with you.",
            "critical_success": "He settles on your windowsill and you have never slept so well. He is the calmest thing in your life.",
            "success": "He comes to stay for a weekend and has a lovely time.",
            "mild_success": "He stays one night and leaves a long silver trail as a thank-you note.",
            "mild_failure": "The colonel can't bear to part with him after all.",
            "failure": "He gets out. It takes him a week, and you watch the whole thing.",
            "critical_failure": "He brings friends. Many friends.",
            "effects": {
                "stress": "-M",
                "happiness": "+S",
            },
            "failure_effects": {
                "stress": "+XS",
            },
        },
    ],
}
