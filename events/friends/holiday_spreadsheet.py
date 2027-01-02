# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   after_friend_holiday_spreadsheet [friends/after_friend_holiday_spreadsheet.py]: fill_it_in_properly on a win (in 2 to 8 days)
#   after_friend_holiday_spreadsheet_badly [friends/after_friend_holiday_spreadsheet_badly.py]: fill_it_in_properly on a loss (in 2 to 8 days)
# --- End of story links ---

# The Holiday Spreadsheet

EVENT = {
    "id": "friend_holiday_spreadsheet",
    "stages": ["young_adult", "adult"],
    "title": "The Holiday Spreadsheet",
    "description": (
        "One of your friends has sent a spreadsheet to plan the group holiday. It has seven tabs, "
        "colour coding and a column called 'Vibes'. Your name appears in cell F14 next to 'Responsible for snacks'.\n\n"
        "A deadline is highlighted in red."
    ),
    "options": [
        {
            "label": "Fill it in properly",
            "text_variants": [
                {
                    "conditions": {"experiences": ["travelled"]},
                    "success": "Having actually seen the world, you fill in every cell, including a tab on which ferries to avoid. A thumbs-up and a single tear emoji.",
                    "critical_success": "Your notes from your year of travelling are so good that the sheet is renamed after you.",
                    "failure": "You suggest somewhere you loved on your travels. In sorting the tab, you delete the budget.",
                }
            ],
            "description": "Careful and boring.",
            "critical_success": "Your tab is so tidy it gets used as the template. You are asked to run the next trip, and you are secretly delighted.",
            "success": "You fill in every cell. Your friend sends you a thumbs-up and a single tear emoji.",
            "mild_success": "You fill most of it in. The 'Vibes' column remains a mystery.",
            "mild_failure": "You overwrite someone else's flight details. They discover this mid-booking.",
            "failure": "You delete a column by accident. It was the budget.",
            "critical_failure": "You change the destination to 'Home' by mistake. Half the group has already booked.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "+S", "social": "+M"},
        },
        {
            "label": "Ignore it until the deadline",
            "text_variants": [
                {
                    "conditions": {"flags": ["item_uncle_rons_caravan"]},
                    "success": "At the last minute you offer Uncle Ron's caravan. The whole spreadsheet becomes irrelevant and you are a hero.",
                    "failure": "The group books without you. You spend the week in Uncle Ron's caravan, in your own drive.",
                }
            ],
            "description": "It will sort itself out.",
            "critical_success": "Somebody else fills in your boxes and gets everything right. You are praised for being so relaxed.",
            "success": "You fill it in at the last minute and it is surprisingly fine.",
            "mild_success": "You make the deadline by six minutes. Nobody says anything, but they all saw.",
            "mild_failure": "You miss it by an hour and get a pointed message with three full stops.",
            "failure": "The group books without you. You are given the sofa bed and a pillow shaped like a banana.",
            "critical_failure": "The spreadsheet has already been moved to a new document. Nobody told you. It looks like you are no longer invited.",
            "checks": {"social": 1},
            "effects": {"stress": "-S", "social": "-S"},
        },
        {
            "label": "Add a silly tab",
            "key": "add_a_ludicrous_tab",
            "text_variants": [
                {
                    "conditions": {"flags": ["-has_job"]},
                    "critical_failure": "Your tab accidentally gets sent to everyone's parents through the shared link. It includes a suggestion about karaoke.",
                },
                {
                    "conditions": {"happened": [{"event": "friend_left_turn_van"}]},
                    "success": "Your tab is called 'Routes Using Only Left Turns'. Anyone who was in that van cries laughing, and half of it ends up in the plan.",
                    "failure": "Your tab proposes the van. It is deleted with a single word: 'Never.'",
                },
            ],
            "description": "Bring the fun.",
            "critical_success": "Your 'Activities' tab includes a crocodile-wrestling day. Everyone votes for it, and you are legends.",
            "success": "The tab makes everybody laugh and half your suggestions end up in the plan.",
            "mild_success": "Your tab gets two likes and one question mark.",
            "mild_failure": "Nobody notices the tab for three days. Then somebody asks if it is a virus.",
            "failure": "The organiser deletes your tab with a comment: 'Please be serious.' You are not serious.",
            "critical_failure": "Your tab accidentally gets sent to everyone's boss through the shared link. It includes a suggestion about karaoke.",
            "performance_lost": {"critical_failure": "-M"},
            "checks": {"social": 1, "happiness": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Take over the planning",
            "description": "Someone has to be in charge.",
            "critical_success": "You create a gleaming, fair, colour-coded plan. The group names you 'Captain'. You have never felt such pride.",
            "success": "The plan is better and the group is relieved. The organiser is only slightly sulky.",
            "mild_success": "You take over, but now everyone messages you with questions at 11pm.",
            "mild_failure": "The organiser feels undermined and makes you a 'View only' user.",
            "failure": "The group splits into two camps: Spreadsheet and Chaos. You are Chaos's reluctant leader.",
            "critical_failure": "Your changes start a war of comments. By teatime, eleven friends are not speaking to each other.",
            "checks": {"social": 1, "intelligence": 1},
            "effects": {"social": "+S", "stress": "+M"},
        },
    ],
}
