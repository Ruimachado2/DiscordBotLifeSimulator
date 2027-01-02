# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   dare_shed_roof_trampoline [daredevils/shed_roof_trampoline.py]: tell_next_door on a loss (in 2 to 8 days)
# May book:
#   then_dare_shed_roof_trampoline [daredevils/then_dare_shed_roof_trampoline.py]: give_a_heartfelt_speech on a win (in 2 to 8 days)
# --- End of story links ---

# Follows dare_shed_roof_trampoline, when "tell_next_door" went badly.

EVENT = {
    "id": "after_dare_shed_roof_trampoline",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "dare_shed_roof_trampoline",
        "option": "tell_next_door",
        "outcome": "loss",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
    ],
    "title": "The Court of the Shed",
    "description": "You told next door about the **shed roof jump**, and you have not heard the last of it. You have been told to come to a court meeting on the trampoline. There is a judge in a tea towel wig.",
    "options": [
        {
            "label": "Give a heartfelt speech",
            "description": "Explain yourself.",
            "critical_success": "You speak so movingly about your friends' ankles that the judge weeps into the wig. Case dismissed, with snacks.",
            "success": "They agree you meant well. You are forgiven.",
            "mild_success": "They let you off with a warning and a biscuit.",
            "mild_failure": "You lose your place halfway and the jury starts bouncing.",
            "failure": "You are found guilty of being sensible.",
            "critical_failure": "You are sentenced to wear the tea towel to the shops.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"happiness": "-S"},
            "checks": {"social": 1},
            "conduct": "honest",
        },
        {
            "label": "Bring peace offerings",
            "description": "Sweets all round.",
            "critical_success": "Your sweets are so good that the court stops for the whole summer.",
            "success": "A bag of sweets buys a full pardon.",
            "mild_success": "The judge takes the sweets and considers it.",
            "mild_failure": "There are not enough sweets. There is nearly a riot.",
            "failure": "You brought the liquorice sort. It counts against you.",
            "critical_failure": "Next door thinks you are feeding a mob on the trampoline and calls a halt to everything, you included.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"stress": "+S"},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Do not turn up",
            "description": "You owe nobody anything.",
            "critical_success": "The court collapses without you, along with one end of the trampoline. You were wise.",
            "success": "They lose interest by lunchtime.",
            "mild_success": "They put you on trial without you and fine you one crisp.",
            "mild_failure": "They put you on trial without you and find you very guilty.",
            "failure": "The court moves to your doorstep.",
            "critical_failure": "The verdict is chalked on the pavement in enormous letters for everyone to read.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
