# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   manor_clive_calls [haunted_manor/clive_calls.py]: go_and_help_him, teach_him_spoons_over_the_phone on a win (in 8 to 18 days)
# --- End of story links ---

# Clive has got the hang of his ghost, thanks to you.

EVENT = {
    "id": "manor_clive_housewarming",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "after": [
        {
            "event": "manor_clive_calls",
            "option": "go_and_help_him",
            "outcome": "win",
            "in_days": [8, 18],
        },
        {
            "event": "manor_clive_calls",
            "option": "teach_him_spoons_over_the_phone",
            "outcome": "win",
            "in_days": [8, 18],
        },
    ],
    "title": "Clive's Housewarming",
    "description": "Thanks largely to you, Clive and Spindle are now on speaking terms, and Clive is throwing a housewarming at Mallowmere Hall. The invitation is in Spindle's handwriting. At the bottom he has added: 'Forks will be provided. Behaviour is expected.'",
    "options": [
        {
            "label": "Go, and mind your forks",
            "description": "Start with the outside fork. You think.",
            "critical_success": "Spindle watches you all evening and at the end gives one small nod. Clive says he's been working for that nod for weeks and never had it.",
            "success": "A lovely evening in the house that was almost yours. Nobody is corrected.",
            "mild_success": "You're only corrected twice, both about bread.",
            "mild_failure": "You use the fish fork on a cheese. The candles go out.",
            "failure": "Spindle sends you to eat in the little washing-up room, with Clive.",
            "critical_failure": "You put your elbow on the table and every portrait turns to the wall for a week.",
            "checks": {"intelligence": 1},
            "effects": {"social": "+L", "happiness": "+M"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Bring Clive a houseplant",
            "description": "Something that won't mind ghosts.",
            "critical_success": "The plant flowers overnight. Spindle claims it was his doing, and Clive insists you take home a silver sugar bowl full of thank-you money.",
            "success": "Clive is delighted and names it after you.",
            "mild_success": "Clive likes it, though Spindle moves it an inch every hour.",
            "mild_failure": "It's a cactus. Spindle walks through it and takes it personally.",
            "failure": "It wilts in the hall before you've got your coat off.",
            "critical_failure": "The plant is haunted by teatime, and now Clive has two problems.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+M", "money": "+S"},
            "failure_effects": {"money": "-XS"},
        },
        {
            "label": "Ask Clive if he has any regrets",
            "description": "Just curious.",
            "critical_success": "'Only that I underpaid,' says Clive, and writes you a cheque for the difference there and then.",
            "success": "'None,' says Clive, fondly straightening a spoon. It's nice to know it went to a good home.",
            "mild_success": "He talks about the damp for an hour.",
            "mild_failure": "He asks if you'd like it back. Spindle looks very hopeful and you have to say no.",
            "failure": "He shows you the heating bills and asks you to help pay them.",
            "critical_failure": "He bursts into tears into the soup. Spindle blames you for the soup.",
            "checks": {"social": 1},
            "effects": {"money": "+M"},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Send your apologies",
            "description": "You've done your bit.",
            "critical_success": "Spindle delivers a slice of cake to you personally, at midnight, on a tray. Excellent manners.",
            "success": "Clive sends a photo of the party. Everyone is holding the right fork.",
            "mild_success": "Clive rings from the party to ask which spoon.",
            "mild_failure": "Clive rings from the party every ten minutes.",
            "failure": "Your reply was on lined paper. Spindle does not forgive lined paper.",
            "critical_failure": "The whole party comes round to yours, ghost included.",
            "checks": {"stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"stress": "+XS"},
        },
    ],
}
