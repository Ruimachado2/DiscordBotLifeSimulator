# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   super_headless_jogger [supernatural/headless_jogger.py]: offer_to_find_his_head on a win (in 5 to 15 days)
# --- End of story links ---

# The headless jogger, head recovered, enters a fun run.

EVENT = {
    "id": "super_jogger_fun_run",
    "title": "He's Entered the Fun Run",
    "stages": ["teen", "young_adult", "adult"],
    "once": True,
    "after": {
        "event": "super_headless_jogger",
        "option": "offer_to_find_his_head",
        "outcome": "win",
        "in_days": [5, 15],
    },
    "description": "The jogger whose head you went looking for is at your gate at seven. He's wearing a head, almost straight, and two race numbers. 'Town fun run,' he says, actually speaking for once. 'Five kilometres. First time I'll be able to see where I'm going. Run it with me?'",
    "options": [
        {
            "label": "Run it with him",
            "description": "Side by side, four eyes on the road.",
            "critical_success": "You cross the line together in record time. He's so happy his head comes off and he catches it, and the crowd goes wild.",
            "success": "A lovely run. He points out things he has only ever bumped into.",
            "mild_success": "You finish, slowly, chatting.",
            "mild_failure": "His head keeps turning to chat and you collide twice.",
            "failure": "You pull something at kilometre two and he carries you, then forgets which way.",
            "critical_failure": "His head rolls into the canal and you're the one who goes in after it.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "happiness": "+M"},
            "failure_effects": {"health": -15},
        },
        {
            "label": "Race him properly",
            "description": "He's got a head start now.",
            "critical_success": "You beat him by the length of a nose, and he's delighted to have a nose again.",
            "success": "You just beat him at the finish line. He asks for another race every spring.",
            "mild_success": "You finish at exactly the same time. He finds that funny.",
            "mild_failure": "He wins, and looks back to wave.",
            "failure": "He wins by a mile, now that he can see.",
            "critical_failure": "You cut the corner to beat him and are disqualified over the loudspeaker.",
            "checks": {"fitness": 1},
            "effects": {"fitness": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+XS", "social": "-S"},
        },
        {
            "label": "Hand out water and hold the spare number",
            "description": "Somebody has to.",
            "critical_success": "You're so good at it the organisers put you in charge next year, with a small fee up front.",
            "success": "He takes a cup, finds his mouth first time and is thrilled.",
            "mild_success": "You cheer until your voice goes.",
            "mild_failure": "You throw the water at where his head used to be.",
            "failure": "You knock over the table.",
            "critical_failure": "You trip a steward and the whole field goes down.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"social": "-S"},
        },
        {
            "label": "Say you've got a cold",
            "description": "Cough convincingly.",
            "critical_success": "He brings you soup he made himself, and it's superb.",
            "success": "He quite understands and brings you the free T-shirt.",
            "mild_success": "He jogs on the spot, disappointed, then goes.",
            "mild_failure": "He waits for you to feel better, on the spot, all morning.",
            "failure": "He sees you buying crisps. He can see now.",
            "critical_failure": "You catch an actual cold.",
            "checks": {"social": 1},
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
