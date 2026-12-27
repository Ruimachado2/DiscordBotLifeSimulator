# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   post_number_nine_knocks [post_office/number_nine_knocks.py]: deliver_it_yourself on a win (in 3 to 9 days)
# --- End of story links ---

# A Love Letter, Forty Years Late

EVENT = {
    "id": "post_forty_years_late",
    "stages": ["young_adult", "adult", "senior"],
    "title": "A Love Letter, Forty Years Late",
    "description": "You've been sent a letter meant for someone at number 9, dated forty years ago. It begins, 'If you feel the same, meet me by the clock.'",
    "options": [
        {
            "label": "Deliver it yourself",
            "description": "Somebody has to.",
            "critical_success": "The woman at number 9 reads it, grabs her hat and runs to the clock, where he still is. You're guest of honour.",
            "success": "She reads it twice, goes a bit pink and gives you a slice of cake.",
            "mild_success": "She says 'Oh, him,' but she keeps the letter.",
            "mild_failure": "Number 9 is now a young couple who think it's from you.",
            "failure": "It was meant for her sister, and there's been a feud about this for forty years.",
            "critical_failure": "Her husband opens the door, reads it over her shoulder and chases you with a slipper.",
            "checks": {
                "social": 1,
            },
            "effects": {
                "happiness": "+L",
                "social": "+S",
            },
            "sets": {
                "rep": {
                    "neighbours": "+1",
                },
            },
        },
        {
            "label": "Go to the clock",
            "description": "Just to see.",
            "critical_success": "A patient figure waits there with flowers. You explain, he laughs, and somehow you're both happier than in years.",
            "success": "You find a bench with initials scratched in it. It's rather lovely.",
            "mild_success": "The clock is there. It's ten minutes slow.",
            "mild_failure": "You wait an hour in drizzle for nobody at all.",
            "failure": "A stranger thinks you're their blind date and is disappointed.",
            "critical_failure": "You're still waiting at midnight, sighing at buses, with a stinking cold on the way.",
            "effects": {
                "happiness": "+M",
                "health": "+XS",
            },
            "failure_effects": {
                "health": "-S",
            },
            "failure_sets": {
                "flags": ["mood_heartbroken"],
            },
        },
        {
            "label": "Read it to {partner}",
            "description": "It's too good not to share.",
            "critical_success": "{partner} cries, then writes you one back that's far better. You're hopelessly smitten all over again.",
            "success": "You and {partner} read it in bed and hold hands.",
            "mild_success": "{partner} says the spelling is poor.",
            "mild_failure": "{partner} asks why you never write like that.",
            "failure": "{partner} thinks you're confessing to something.",
            "critical_failure": "{partner} finds the clock idea so romantic that you're made to stand under it in a gale.",
            "conditions": {
                "partner": ["dating", "married"],
            },
            "effects": {
                "happiness": "+L",
            },
            "failure_effects": {
                "stress": "+S",
            },
            "sets": {
                "flags": ["mood_in_love"],
            },
            "text_variants": [
                {
                    "conditions": {
                        "happened": [
                            {
                                "event": "post_number_nine_knocks",
                            },
                        ],
                    },
                    "success": "After the last one, {partner} insists on a proper reading, with voices. You end up holding hands.",
                },
            ],
        },
        {
            "label": "Pop it back in the post",
            "description": "Not your business.",
            "critical_success": "The sorting office traces the rightful owner, who sends you a thank-you cheque.",
            "success": "Off it goes. Your conscience is clear.",
            "mild_success": "It goes back, though you did read it twice.",
            "mild_failure": "You wonder about it for weeks.",
            "failure": "It's delivered back to you, again and again.",
            "critical_failure": "You're accused of tampering with forty-year-old mail and pay a penalty.",
            "difficulty": "easy",
            "effects": {
                "stress": "-XS",
            },
            "money_gained": {
                "critical_success": "+S",
            },
            "money_lost": {
                "critical_failure": "-S",
            },
        },
    ],
}
