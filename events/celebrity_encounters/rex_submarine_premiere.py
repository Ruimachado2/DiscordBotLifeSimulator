# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   celeb_body_double [celebrity_encounters/action_star_body_double.py]: do_his_chat_show_interview on a win (in 8 to 20 days)
# --- End of story links ---

EVENT = {
    "id": "celeb_rex_submarine_premiere",
    "title": "The Submarine Premiere",
    "description": "Rex Granitejaw's war film is finished at last. Since your chat show appearance it has, after one thing and another, acquired a time-travelling submarine. There's a ticket for you at the door and a note from Rex: 'THIS IS YOUR FAULT.'",
    "stages": ["young_adult", "adult", "senior"],
    "once": True,
    "followup_only": True,
    "after": {
        "event": "celeb_body_double",
        "option": "do_his_chat_show_interview",
        "in_days": [8, 20],
        "outcome": "win",
    },
    "options": [
        {
            "label": "Walk the red carpet as Rex",
            "checks": {"social": 1},
            "effects": {"happiness": "+L", "social": "+M"},
            "failure_effects": {"stress": "+S"},
            "critical_failure": "Rex walks the same carpet at the same moment. The photographers choose him. So does his own gran.",
            "failure": "A reporter asks about the submarine. You say 'what submarine?' It is on the poster.",
            "mild_failure": "Your borrowed suit splits on the step, in high definition.",
            "mild_success": "You get a few flashes before somebody notices you're slightly rained on.",
            "success": "You pose, smoulder and sign autographs. Rex watches from the car, taking notes.",
            "critical_success": "You're so good that Rex goes home early and relieved, and the studio books you for the sequel's premiere.",
        },
        {
            "label": "Enjoy the film from the back row",
            "effects": {"happiness": "+M", "stress": "-M"},
            "failure_effects": {"happiness": "-S"},
            "critical_failure": "You laugh at the sad bit and Rex, two seats along, hears every second.",
            "failure": "The submarine is only in it for nine seconds. You feel personally robbed.",
            "mild_failure": "A very tall man sits in front of you for two hours and ten minutes.",
            "mild_success": "It's a strange film. The submarine is easily the best part.",
            "success": "The submarine arrives and the whole cinema cheers. You mouth 'that was me' into the dark.",
            "critical_success": "The credits say 'Submarine: based on a panic by you'. You stay until the lights come up.",
        },
        {
            "label": "Ask for your story credit",
            "checks": {"intelligence": 1, "social": 1},
            "effects": {"money": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+XS"},
            "critical_failure": "Their lawyers point out you said it while being Rex, so Rex thought of it.",
            "failure": "A very polite man explains that chat shows don't count.",
            "mild_failure": "You're offered a submarine keyring and a form.",
            "mild_success": "They give you a small fee to stop asking.",
            "success": "A proper cheque and your name in small letters. Very small.",
            "critical_success": "A cheque, a credit and lunch with the director, who wants to know what else you've got.",
        },
        {
            "label": "Stay away and let Rex have it",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
            "critical_failure": "Rex tells the press the submarine was his idea. You shout at the telly until late.",
            "failure": "The empty seat with your name on it is on the evening news.",
            "mild_failure": "You spend the night wondering if it was any good.",
            "mild_success": "A quiet evening. Rex sends a photo of the submarine.",
            "success": "A quiet evening, and a hamper from Rex: 'Thank you for not coming.'",
            "critical_success": "Rex sends the model submarine round as a present. It's lovely in the bath.",
        },
    ],
}
