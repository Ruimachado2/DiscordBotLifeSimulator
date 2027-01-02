# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   net_ringtone_remix [internet_fame/ringtone_remix.py]: make_your_own_remix on a win (in 2 to 8 days)
# May book:
#   then_net_ringtone_remix [internet_fame/then_net_ringtone_remix.py]: make_a_track_together on a win (in 2 to 8 days)
# --- End of story links ---

# Follows net_ringtone_remix, when "make_your_own_remix" went well.

EVENT = {
    "id": "after_net_ringtone_remix",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "net_ringtone_remix",
        "option": "make_your_own_remix",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "DJ Brian Has Heard It",
    "description": "You made your own remix of the ringtone and it got a friendly hearing. Now DJ Brian has been in touch: he wants **a collaboration**, and he's bringing his drum machine.",
    "options": [
        {
            "label": "Make a track together",
            "description": "Two artists, one ring.",
            "critical_success": "The result is a masterpiece and the whole town hums it for a month.",
            "success": "A great tune, and you share a small amount of money.",
            "mild_success": "A decent track. He insists on a lot of air horn.",
            "mild_failure": "You can't agree on the beat and release two halves.",
            "failure": "He records over your part with more of himself.",
            "critical_failure": "The drum machine blows the fuses in the whole street.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+L", "success": "+M"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Play a live set",
            "description": "Just you, him and a phone.",
            "critical_success": "The crowd goes wild when your phone rings on the beat. You are legends.",
            "success": "A great night and a free drink.",
            "mild_success": "Twelve people dance. All twelve mean it.",
            "mild_failure": "Your phone is on silent for the big moment.",
            "failure": "Your mum rings in the middle of it and you answer.",
            "critical_failure": "The phone dies and DJ Brian makes you do the noise with your mouth for an hour.",
            "effects": {"social": "+M", "fitness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "checks": {"social": 1},
        },
        {
            "label": "Sell him your bit",
            "description": "Let him take it from here.",
            "critical_success": "He pays far more than it's worth, in a carrier bag full of notes, and calls you a genius.",
            "success": "A fair price for an afternoon's fun.",
            "mild_success": "He pays in part, and the rest in badges.",
            "mild_failure": "He doesn't pay you. He says people will hear your name.",
            "failure": "He sends you a bill for listening to it.",
            "critical_failure": "You somehow sign over your actual ringtone and must pay to hear your own phone.",
            "critical_success_effects": {"money": 300},
            "effects": {"stress": "-S", "money": "+M"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {"failure": "-S", "critical_failure": "-S"},
        },
    ],
}
