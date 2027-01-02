# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   rel_baby_question [relationships/baby_question.py]: get_a_dog_first (in 3 to 8 days)
# --- End of story links ---

# Days after "Get a dog first": Waffles brings the baby question back.

EVENT = {
    "id": "rel_waffles_verdict",
    "conditions": {
        "partner": ["dating", "married"],
        "pets": {
            "min": 1,
        },
    },
    "once": True,
    "after": {
        "event": "rel_baby_question",
        "option": "get_a_dog_first",
        "outcome": "any",
        "in_days": [3, 8],
    },
    "title": "Waffles Has Been Practising",
    "description": "You got a dog as a practice baby. The vet just calls it a dog, but it still only answers to Waffles. {partner} would like to see how the practice is going. Waffles has arrived wearing a nappy that came from nobody knows where, and carrying one of your socks, very gently, in a cradle made of your other socks.",
    "options": [
        {
            "label": "Declare the practice a success",
            "description": "You're clearly naturals.",
            "critical_success": "{partner} draws up a certificate. Waffles signs it with a paw. You both feel ready for anything, up to and including a second dog.",
            "success": "You agree that everyone is still alive and only two chairs are broken. That's a pass.",
            "mild_success": "You pass, but with some comments. Most of the comments are about the recycling.",
            "mild_failure": "Waffles is sick on the certificate before you can sign it.",
            "failure": "{partner} reads out a list of everything Waffles has eaten. It takes a while.",
            "critical_failure": "Halfway through your speech, Waffles comes in with the house keys, which should be in the front door. All three of you are locked in.",
            "checks": {"social": 1},
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+XS"},
        },
        {
            "label": "Take Waffles to training classes",
            "description": "Practice for the practice.",
            "critical_success": "Waffles passes top of the class and starts helping the teacher. You take all the credit.",
            "success": "Waffles learns 'sit'. You and {partner} learn to agree on how to say it.",
            "mild_success": "Waffles learns 'sit', but only when facing north.",
            "mild_failure": "Waffles learns 'sit' from watching you give up and sit on the floor.",
            "failure": "Waffles is asked to stay away from classes for a while.",
            "critical_failure": "The whole class follows Waffles out of the door and down the high street.",
            "checks": {"intelligence": 1, "stress": -1},
            "effects": {"social": "+M", "money": "-XS"},
        },
        {
            "label": "Blame each other for the socks",
            "description": "It was your job to close the drawer.",
            "critical_success": "The argument is so silly you both end up on the floor laughing, with Waffles joining in. Best evening in weeks.",
            "success": "You sort it out: {partner} takes mornings, you take socks.",
            "mild_success": "You agree it was nobody's fault, and somehow that it was a bit yours.",
            "mild_failure": "Waffles watches you both argue and then goes to live in the bath for the evening.",
            "failure": "The argument moves from socks to bins to something said years ago at a wedding.",
            "critical_failure": "Waffles, upset by the shouting, buries {partner}'s shoes and your dignity in the same hole.",
            "checks": {"social": 1, "stress": -1},
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
        {
            "label": "Let Waffles sleep in the middle",
            "description": "Just this once.",
            "critical_success": "You all sleep beautifully. {partner} whispers that this is what family feels like. Waffles farts.",
            "success": "A warm, crowded, very good night.",
            "mild_success": "Waffles sleeps across both pillows. You get a corner each.",
            "mild_failure": "Waffles has a running dream all night. Mostly into your ribs.",
            "failure": "'Just this once' becomes the law of the house.",
            "critical_failure": "Waffles takes the whole bed and growls when you come back. You're on the sofa until further notice.",
            "checks": {"happiness": 1},
            "effects": {"happiness": "+S", "health": "+XS"},
            "failure_effects": {"stress": "+XS"},
        },
    ],
}
