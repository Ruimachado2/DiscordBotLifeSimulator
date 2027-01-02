# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_home_ironing_mountain [home_life/after_home_ironing_mountain.py]: put_it_off_for_another_week on a win (in 2 to 8 days)
#   after_home_ironing_mountain_badly [home_life/after_home_ironing_mountain_badly.py]: put_it_off_for_another_week on a loss (in 2 to 8 days)
# --- End of story links ---

# The Ironing Mountain

EVENT = {
    "id": "home_ironing_mountain",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "title": "The Ironing Mountain",
    "description": (
        "The ironing basket has become the ironing mountain. It has a summit, a weather "
        "system and a small, dark cave where a duvet cover has gone to live.\n\n"
        "You have one clean shirt left, and it is in there somewhere."
    ),
    "options": [
        {
            "label": "Iron the lot, with a film on",
            "text_variants": [
                {
                    "conditions": {
                        "happened": [{"event": "invent_laundry_folder"}],
                        "not_happened": [
                            {
                                "event": "invent_laundry_folder",
                                "option": "give_it_to_your_most_chaotic_friend",
                            }
                        ],
                    },
                    "mild_success": "The folding basket watches, hurt. You iron most of it.",
                    "success": "The folding basket hands you each item in turn, mostly shaped like owls. The mountain is gone by bedtime.",
                    "failure": "The folding basket tries to help. You scorch a lovely top that it had just folded into an owl.",
                },
            ],
            "description": "A proper, calm marathon.",
            "critical_success": "By the end of the second film every shirt is crisp, you've forgotten you were doing a chore and you feel like a new person, freshly ironed.",
            "success": "A long, steamy evening and the mountain is gone. You feel pleasingly clean and capable.",
            "mild_success": "You do most of it and the rest 'doesn't need ironing, technically'. Good enough.",
            "mild_failure": "You do half, lose the film's plot and press a crease into the wrong side of a good shirt.",
            "failure": "You scorch a lovely top and the room smells like a burnt biscuit. The mountain looks smug.",
            "critical_failure": "You leave the iron on a favourite jumper while you answer the door. The jumper now has a perfect iron-shaped hole, like a small crop circle.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"money": "-S", "stress": "+S"},
        },
        {
            "label": "Steam them in the bathroom",
            "description": "Hang them up and have a long shower.",
            "critical_success": "The shirts hang there smooth, soft and fresh, and the shower was lovely. You have discovered a genius method and tell nobody.",
            "success": "Most of the creases fall out. You smell of eucalyptus and look presentable enough.",
            "mild_success": "It half works. The shirts look 'lived in', which you decide is a style.",
            "mild_failure": "The shirts are damp, creased and cold. You wear one anyway and feel like a wet bag.",
            "failure": "The mirror fogs, the paint bubbles and a shirt falls into the bath. You fish it out sadly.",
            "critical_failure": "The shower curtain wraps itself around you in a dramatic clinging way, and the shirts all fall off the rail at once.",
            "checks": {"intelligence": 1},
            "effects": {"happiness": "+S", "stress": "-S"},
            "failure_effects": {"stress": "+S"},
        },
        {
            "label": "Put it off for another week",
            "description": "The mountain isn't going anywhere.",
            "critical_success": "You spend the evening doing something fun, and later find that the mountain has shrunk. Somebody gave in and did some, and nobody will admit to it. A miracle.",
            "success": "You have a lovely, guilt-free evening. The mountain gets a blanket thrown over it, like a sleeping beast.",
            "mild_success": "You relax, mostly. A small voice in the back of your head complains every ten minutes.",
            "mild_failure": "You discover you have nothing to wear on Monday, and you really wish you had done the ironing.",
            "failure": "The mountain grows by a duvet and two towels. It now has its own gravity.",
            "critical_failure": "The mountain topples in the night with you asleep at the foot of it. Nobody ever digs you out. A cat climbs to the top and settles.",
            "deadly": "Buried by their own ironing",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"stress": "+M"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "text_variants": [
                {
                    "conditions": {"flags": ["has_henchperson"]},
                    "success": "{hench} says this is not what a henchperson is for, then does it beautifully, in neat, sharp squares.",
                    "failure": "{hench} takes the job personally and loses one of your shirts. You end up comforting {hench}.",
                }
            ],
            "label": "Pay someone else to do it",
            "description": "Money for a clean shirt.",
            "critical_success": "The person you hire turns out to be a wizard of ironing. They also give you tips, a free tea towel and a long, interesting chat.",
            "success": "You hand over the basket and get it back in a day, all folded in neat, sharp squares. It's worth every penny.",
            "mild_success": "It's done well enough, though one shirt now has a very unusual fold.",
            "mild_failure": "They do it well but charge a bit more than you thought. You pay and try not to wince.",
            "failure": "They lose one of your shirts and apologise so sincerely you end up comforting them.",
            "critical_failure": "They return the basket with a note saying 'we decided to throw out the duvet cover'. It was a good duvet cover.",
            "checks": {"money": 1},
            "effects": {"money": "-S", "stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
