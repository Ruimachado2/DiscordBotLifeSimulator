# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_net_ringtone_remix [internet_fame/after_net_ringtone_remix.py]: make_a_track_together on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_net_ringtone_remix, when "make_a_track_together" went well.

EVENT = {
    "id": "then_net_ringtone_remix",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_net_ringtone_remix",
        "option": "make_a_track_together",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Difficult Second Track",
    "description": "Your track with DJ Brian turned out well. He is back already, with his drum machine and **big ideas about an album**.",
    "options": [
        {
            "label": "Make the album",
            "description": "Clear the weekend",
            "critical_success": "Twelve great songs and a record deal at the hardware shop. The money is better than either of you dreamed.",
            "success": "A fine little album that sells to friends and several strangers.",
            "mild_success": "You get six good songs and six air horns.",
            "mild_failure": "Every song is the same song.",
            "failure": "You spend the weekend arguing about a cowbell.",
            "critical_failure": "The speaker blows up and takes a lamp with it.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "money_gained": {"critical_success": "+M", "success": "+S", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Throw a launch party",
            "description": "For a single track",
            "critical_success": "The party is the talk of the town and you dance until your feet give up.",
            "success": "A happy crowd and a lot of dancing.",
            "mild_success": "A small party, mostly DJ Brian.",
            "mild_failure": "The music is too loud for anyone to hear what it is.",
            "failure": "The crisps run out and so does the good mood.",
            "critical_failure": "The neighbours shut it down and somebody sits on your cake.",
            "effects": {"social": "+M", "fitness": "+XS", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "money_lost": {
                "critical_success": "-S",
                "success": "-S",
                "mild_success": "-S",
                "mild_failure": "-S",
                "failure": "-S",
                "critical_failure": "-M",
            },
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Stop while you're ahead",
            "key": "go_out_on_a_high",
            "description": "One hit and done",
            "critical_success": "He is so moved by how much you care about art that he gives you his share as a goodbye gift.",
            "success": "He understands, and you part as legends.",
            "mild_success": "He understands, mostly, with one sad honk of the air horn.",
            "mild_failure": "He records an album of answers to you.",
            "failure": "He replaces you with a recording of you.",
            "critical_failure": "He releases your outtakes, sneezes and all.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
