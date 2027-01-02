# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   family_runaway_caravan [family_chaos/runaway_caravan.py]: let_it_go on high failure (in 3 to 8 days)
# --- End of story links ---

# Follows the caravan that ended up on the ferry to France.

EVENT = {
    "id": "family_rons_postcard",
    "once": True,
    "title": "A Postcard from Ron",
    "description": "The caravan went to France with Uncle Ron asleep inside it. Now there's a postcard on the mat.\n\n'Woke up. Lovely bread. Have been made deputy mayor of a small village by mistake. Come and get me, or don't. Ron.'",
    "after": {
        "event": "family_runaway_caravan",
        "option": "let_it_go",
        "outcome": "failure",
        "in_days": [3, 8],
    },
    "options": [
        {
            "label": "Go and fetch him",
            "description": "It's only the sea in the way.",
            "critical_success": "The village holds a feast in your honour and Ron comes home with a sash, a cheese the size of a wheel and happy tears.",
            "success": "You find Ron opening a new roundabout and talk him onto the ferry.",
            "mild_success": "You bring Ron home. The caravan stays on as the town library.",
            "mild_failure": "You miss the return ferry and sleep on the caravan floor beside Ron's feet.",
            "failure": "Ron refuses to leave office. You come home alone, with a baguette.",
            "critical_failure": "You're mistaken for his successor and it takes a week and a lot of pointing to get away.",
            "checks": {"social": 1, "health": 1},
            "effects": {"happiness": "+M", "social": "+S"},
        },
        {
            "label": "Send him a postcard back",
            "description": "You can send postcards too.",
            "critical_success": "Your postcard is read out at the village meeting and the whole village votes to send Ron home with presents.",
            "success": "Ron writes back weekly. It becomes the best bit of the family's month.",
            "mild_success": "Your card arrives upside down and Ron takes it as a secret code.",
            "mild_failure": "Ron replies with an invoice for the caravan's parking.",
            "failure": "Your card goes to the wrong Ron, who is now very keen to meet you.",
            "critical_failure": "Ron reads your card as a declaration of war between the village and yours, and signs it as deputy mayor.",
            "effects": {"happiness": "+S", "stress": "-M"},
        },
        {
            "label": "Let Ron have his new life",
            "description": "He's never looked so busy.",
            "critical_success": "Ron thrives, invites the family for free summers for ever and names a lane after you.",
            "success": "He seems happy, so you leave him to it and feel generous.",
            "mild_success": "Mum says you're heartless, then asks about the free summers.",
            "mild_failure": "Mum makes you explain to Gran why her son is in France.",
            "failure": "The family votes you 'person who lost Ron'. It goes on a mug.",
            "critical_failure": "Ron is thrown out of office and arrives on your doorstep with nowhere to live and many views on cheese.",
            "effects": {"stress": "-M"},
        },
    ],
}
