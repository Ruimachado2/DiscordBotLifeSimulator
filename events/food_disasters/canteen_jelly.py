# --- Story links (written by writer_tools.story_links: don't edit) ---
# May book:
#   food_jelly_first_hundred_days [food_disasters/jelly_first_hundred_days.py]: become_its_campaign_manager on a win (in 5 to 14 days)
# --- End of story links ---

# The Canteen Jelly

EVENT = {
    "id": "food_canteen_jelly",
    "title": "The Canteen Jelly Has Risen",
    "description": (
        "The school canteen's green jelly has been on the menu, uneaten, "
        "since 1987. Today it climbed out of its tray, wobbled onto a "
        "table and declared itself head of the student council.\n\n"
        "Nobody can tell if it's joking. It has a petition."
    ),
    "stages": ["teen"],
    "options": [
        {
            "label": "Run against it",
            "description": "Democracy needs a candidate with bones.",
            "critical_success": "You win by a landslide after a heroic speech about free chips. The jelly concedes with dignity and becomes your vice-president.",
            "success": "You beat the jelly in a close vote. It wobbles a gracious congratulations and goes back to its tray.",
            "mild_success": "You win, but the jelly demands a recount. It takes three weeks. Everyone is very tired.",
            "mild_failure": "The jelly wins on a platform of 'longer lunch'. You can't really argue with that.",
            "failure": "The jelly wins every vote, including yours. You're not sure how that happened.",
            "critical_failure": "The jelly wins, names you Minister for Washing Up and makes it compulsory. For a year.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S", "stress": "+S"},
        },
        {
            "label": "Become its campaign manager",
            "description": "Get in on the ground floor of the jelly era.",
            "critical_success": "The jelly wins, abolishes Monday mornings and gives you a badge that says 'Chief Wobbler'. Teachers fear you.",
            "success": "Your slogans ('Set for Success!') carry the jelly to victory. You're the most powerful person in Year 12.",
            "mild_success": "The jelly wins, but takes all the credit and won't return your texts.",
            "mild_failure": "The jelly loses. It blames you, publicly, in a very wobbly voice.",
            "failure": "Halfway through the campaign the jelly melts in the sun. You're left holding the posters.",
            "critical_failure": "The jelly is exposed as having been a blancmange all along. The scandal follows you to every school reunion.",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"social": "+M", "intelligence": "+S"},
        },
        {
            "label": "Eat it",
            "description": "End this before it gets a cabinet.",
            "critical_success": "You eat the jelly in one heroic slurp. The canteen cheers. You are carried out on shoulders, slightly green.",
            "success": "Thirty-nine years of jelly goes down surprisingly well. Lime, mostly. The revolution is over.",
            "mild_success": "You manage half. The other half flees into the vents, muttering about tyranny.",
            "mild_failure": "It tastes of 1987. You spend the afternoon in the nurse's office, humming synth-pop.",
            "failure": "The jelly fights back from the inside. You spend two days learning the meaning of 'wobbly tummy'.",
            "critical_failure": "The jelly is still alive inside you, and it gives speeches. You hear them at night.",
            "checks": {"health": 1},
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"health": "-M"},
        },
        {
            "label": "Tell a teacher",
            "description": "Surely this is against the rules.",
            "critical_success": "The head teacher thanks you, gives you a prefect badge and has the jelly politely rehomed to a nice farm.",
            "success": "The teacher sighs, takes a spoon and deals with it. You get a merit.",
            "mild_success": "The teacher writes a memo about it. Nothing happens, but you get a 'thank you for raising this'.",
            "mild_failure": "The teacher says it's 'a phase' and that the jelly 'has a right to be heard'.",
            "failure": "The teacher turns out to be on the jelly's side. You get detention for 'anti-dessert behaviour'.",
            "critical_failure": "The teacher was the jelly's running mate all along. You get detention until you leave school.",
            "checks": {"intelligence": 1},
            "effects": {"stress": "-M", "intelligence": "+S"},
        },
    ],
}
