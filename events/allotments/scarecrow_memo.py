# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   allot_scarecrow [allotments/scarecrow.py]: dress_it_for_the_job on a win (in 4 to 10 days)
# May book:
#   allot_scarecrow_appraisal [allotments/scarecrow_appraisal.py]: accept_the_post on a win (in 4 to 10 days)
# --- End of story links ---

# A Memo From the Scarecrow

EVENT = {
    "id": "allot_scarecrow_memo",
    "title": "A Memo From Management",
    "after": {
        "event": "allot_scarecrow",
        "option": "dress_it_for_the_job",
        "outcome": "win",
        "in_days": [4, 10],
    },
    "once": True,
    "description": "A crow drops a memo at your feet. The scarecrow you dressed for management has done very well for itself. It is now running the whole allotment and would like you as its assistant.",
    "options": [
        {
            "label": "Accept the post",
            "description": "Somebody has to carry the clipboard.",
            "critical_success": "You are so good at it that the plots have their best week ever and the growers collect some money for you.",
            "success": "A pleasant job, mostly nodding. The birds respect you.",
            "mild_success": "You only get the job for mornings.",
            "mild_failure": "Your first task is to count the peas. You lose your place.",
            "failure": "You are let go by a sack of straw before lunch.",
            "critical_failure": "You file the memos in the compost. All of them.",
            "checks": {"social": 1},
            "effects": {"social": "+M", "happiness": "+S"},
            "money_gained": {"critical_success": "+S"},
        },
        {
            "label": "Ask for your coat back",
            "description": "You dressed it. It owes you.",
            "critical_success": "The coat comes back ironed, with a pocket full of runner beans and a very kind letter about your work.",
            "success": "It hands over the coat without a fuss.",
            "mild_success": "You get the coat. It keeps a button for the files.",
            "mild_failure": "It says it will think about it.",
            "failure": "A crow sits on the coat and will not move.",
            "critical_failure": "You get somebody else's coat, and they would like it back.",
            "effects": {"happiness": "+S", "stress": "-S"},
        },
        {
            "label": "Report it to the committee",
            "description": "This has gone too far.",
            "critical_success": "The committee is so grateful that they name a water butt after you.",
            "success": "The scarecrow is returned to its stick with a small card.",
            "mild_success": "They write it at the very bottom of their list and do nothing.",
            "mild_failure": "The committee, it turns out, now reports to the scarecrow.",
            "failure": "You are asked to fill in a form, in front of the scarecrow.",
            "critical_failure": "The minutes show that you are the one to be moved.",
            "checks": {"intelligence": 1},
            "effects": {"intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
