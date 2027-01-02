# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   date_museum_audio_guide [dating_disasters/museum_audio_guide.py]: share_the_audio_guide on a win (in 2 to 8 days)
# --- End of story links ---

# Follows date_museum_audio_guide, when "share_the_audio_guide" went well.

EVENT = {
    "id": "after_date_museum_audio_guide",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "date_museum_audio_guide",
        "option": "share_the_audio_guide",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
    ],
    "conditions": {"partner": "single"},
    "title": "Another Vase",
    "description": "You once **shared one audio guide** with your date, with its deeply disappointed voice, and rather enjoyed it. A padded envelope arrives from the museum: they're retiring the voice, and it has asked, in writing, for the visitor who only needed half an earpiece.",
    "options": [
        {
            "label": "Go to its leaving do",
            "description": "There will be cheese. It will not approve.",
            "critical_success": "The guide gives a moving, if rude, farewell speech and dedicates its last remark to you. The curator slips you a gift voucher.",
            "success": "You hear one last very rude tour of the café, and it's magnificent.",
            "mild_success": "The batteries are low, so most of the insults arrive slowly. Still lovely.",
            "mild_failure": "It spends the evening saying your coat was a strange choice.",
            "failure": "You laugh at the wrong moment and it refuses to say another word to anyone.",
            "critical_failure": "You knock over the plinth it's resting on, and there's a bill for the plinth.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Offer it a retirement home",
            "description": "Your kitchen could use some criticism.",
            "critical_success": "It moves in and turns out to know a lot about damp. Your house has never been so well run.",
            "success": "It settles on the windowsill and judges your mugs, fondly.",
            "mild_success": "It comes home with you and only speaks on Sundays.",
            "mild_failure": "It says your kitchen is 'the lesser gallery' and sulks.",
            "failure": "It announces your sock drawer to a visitor.",
            "critical_failure": "It narrates your bath, in detail, through the door.",
            "effects": {"happiness": "+S", "intelligence": "+S"},
            "failure_effects": {"stress": "+S"},
            "checks": {"intelligence": 1},
            "conduct": "kind",
        },
        {
            "label": "Record a better voice",
            "description": "Audition to be the new guide.",
            "critical_success": "The museum hires your warm, cheerful voice on the spot and pays you by the vase.",
            "success": "They use your voice in the coin room, where it's very popular.",
            "mild_success": "You get one display case. It's a spoon, but it's yours.",
            "mild_failure": "You say 'um' for the whole of the Romans.",
            "failure": "The old voice shouts rude things at you until you give up.",
            "critical_failure": "Your audition is played to the whole building, including the bit where you were practising.",
            "effects": {"happiness": "+S", "social": "+S"},
            "failure_effects": {"stress": "+S", "happiness": "-XS"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+S"},
        },
    ],
}
