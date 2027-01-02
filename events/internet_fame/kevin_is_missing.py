# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   net_pigeon_fan_page [internet_fame/pigeon_fan_page.py]: any option except shut_the_window_and_ignore_it on a win (in 5 to 14 days)
# May book:
#   net_kevin_brings_family [internet_fame/kevin_brings_family.py]: close_the_page_and_wait_by_the_window on a win (in 6 to 15 days); search_the_whole_town on mild success or high success (in 6 to 15 days)
# --- End of story links ---

# Follows looking after Kevin the pigeon's fame: the star doesn't show up for work.

EVENT = {
    "id": "net_kevin_is_missing",
    "title": "Where Is Kevin?",
    "description": "Kevin has not been on the window ledge for three days. The fan page is very worried, there's a candlelit vigil on your pavement, and a man from a breakfast show wants to know what you've done with him.",
    "stages": ["teen", "young_adult", "adult", "senior"],
    "once": True,
    "after": [
        {
            "event": "net_pigeon_fan_page",
            "option": "run_the_account_as_kevin",
            "outcome": "win",
            "in_days": [5, 14],
        },
        {
            "event": "net_pigeon_fan_page",
            "option": "feed_kevin_better_seed",
            "outcome": "win",
            "in_days": [5, 14],
        },
        {
            "event": "net_pigeon_fan_page",
            "option": "sell_the_kevin_mugs",
            "outcome": "win",
            "in_days": [5, 14],
        },
    ],
    "options": [
        {
            "label": "Search the whole town",
            "description": "Every ledge. Every chip shop.",
            "critical_success": "You find him on the war memorial with a wife and two enormous chicks. The photo breaks every record the page has.",
            "success": "He's outside the bakery, fat and not bothered. You bring him home to a hero's welcome, yours.",
            "mild_success": "You find a pigeon who is probably Kevin. The fans choose to believe.",
            "mild_failure": "You follow the wrong pigeon for four miles.",
            "failure": "You search all day in the drizzle and come home with nothing but a cold and a leaflet.",
            "critical_failure": "You lean too far over a multi-storey to check a ledge, and over you go. Kevin watches you pass from the floor below.",
            "effects": {"happiness": "+L", "social": "+S"},
            "failure_effects": {"health": -15, "stress": "+S"},
            "checks": {"fitness": 1},
            "deadly": "Leaned off a multi-storey looking for a pigeon",
        },
        {
            "label": "Post an old photo and say he's fine",
            "description": "What the fans don't know.",
            "critical_success": "Kevin lands on your ledge one minute after you post it, so what you said is true after all.",
            "success": "The vigil blows out its candles and goes home for tea.",
            "mild_success": "Most of them believe it. A few are zooming in on the clouds.",
            "mild_failure": "Someone points out the Christmas lights in the background. It isn't December.",
            "failure": "You're found out. 'PIGEONGATE', says the man from the breakfast show.",
            "critical_failure": "The fans storm your ledge looking for him and take the gutter with them.",
            "effects": {"stress": "-M", "social": "+S"},
            "failure_effects": {"social": "-M", "stress": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Hold auditions for a new Kevin",
            "description": "The show must go on.",
            "critical_success": "The winning pigeon is even better, and the original comes back to judge him. A double act is born, and so is the merchandise.",
            "success": "A grey understudy takes the ledge. Nobody notices a thing.",
            "mild_success": "Your new Kevin is willing but has one leg more than expected.",
            "mild_failure": "Forty pigeons turn up and none of them will leave.",
            "failure": "The new Kevin is a seagull. Fans are not fooled.",
            "critical_failure": "The original returns mid-audition. The fight is filmed, and you're named as the organiser.",
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"stress": 15, "social": "-S"},
            "money_lost": {"critical_failure": "-S"},
            "difficulty": "hard",
        },
        {
            "label": "Close the page and wait by the window",
            "description": "He's a pigeon. He'll come or he won't.",
            "critical_success": "He comes back at dawn, just for you, no cameras. It's the nicest thing that's happened all month.",
            "success": "He turns up on Sunday. You share some toast in a friendly silence.",
            "mild_success": "He passes by overhead and looks down, you think.",
            "mild_failure": "A different pigeon arrives and is rude.",
            "failure": "You wait and wait. The ledge stays empty and you miss him more than is reasonable.",
            "critical_failure": "He returns, to next door's ledge, and looks you dead in the eye while he eats their seed.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"happiness": "-M"},
        },
    ],
}
