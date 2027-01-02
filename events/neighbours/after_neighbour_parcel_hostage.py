# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   neighbour_parcel_hostage [neighbours/parcel_hostage.py]: write_a_ransom_note_back on a win (in 2 to 8 days)
# May book:
#   then_neighbour_parcel_hostage [neighbours/then_neighbour_parcel_hostage.py]: just_go_and_ask_politely on a win (in 2 to 8 days)
# --- End of story links ---

# Follows neighbour_parcel_hostage, when "write_a_ransom_note_back" went well.

EVENT = {
    "id": "after_neighbour_parcel_hostage",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "neighbour_parcel_hostage",
        "option": "write_a_ransom_note_back",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "A Gift for Menace",
    "description": "Your ransom note to number 9 **got your parcel back**, and now you are famous for it. A woman from two doors down is at the door with scissors, a glue stick and a complaint: someone has her grass cutter.",
    "options": [
        {
            "label": "Write her a fierce note",
            "key": "write_her_a_stinger",
            "description": "Cut out the angriest letters you can find.",
            "critical_success": "The grass cutter is back within the hour, and she insists on paying you for your art.",
            "success": "Short, sharp and effective.",
            "mild_success": "The grass cutter comes back without its cord.",
            "mild_failure": "The borrower corrects your spelling in red.",
            "failure": "You glue the note to your sleeve.",
            "critical_failure": "The borrower traces it to you and starts holding your post.",
            "effects": {"intelligence": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "shifty",
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Just go and ask politely",
            "description": "Radical, but it might work.",
            "critical_success": "The borrower had simply forgotten, and sends you both home with a fruit loaf.",
            "success": "You come back pushing the grass cutter.",
            "mild_success": "You get the grass cutter and a long story.",
            "mild_failure": "Nobody is in, or so they whisper.",
            "failure": "You are talked into lending them your own ladder.",
            "critical_failure": "You walk into the grass cutter in their hall.",
            "effects": {"social": "+M"},
            "failure_effects": {"health": "-S"},
            "conduct": "kind",
        },
        {
            "label": "Stop writing notes",
            "key": "retire_from_the_note_business",
            "description": "Your glue days are over.",
            "critical_success": "She respects someone who knows when to stop, and leaves you a slice of cake anyway.",
            "success": "She sighs and writes her own.",
            "mild_success": "She borrows your glue stick.",
            "mild_failure": "She leaves all her newspaper scraps in your hall.",
            "failure": "She sends you a ransom note about it.",
            "critical_failure": "Her note is terrible, and everyone assumes you wrote it.",
            "effects": {"stress": "-S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
