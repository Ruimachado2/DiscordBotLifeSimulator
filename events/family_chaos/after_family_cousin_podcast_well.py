# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   family_cousin_podcast [family_chaos/cousin_podcast.py]: take_over_the_podcast on a win (in 2 to 8 days)
# --- End of story links ---

# Follows family_cousin_podcast, when "take_over_the_podcast" went well.

EVENT = {
    "id": "after_family_cousin_podcast_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "family_cousin_podcast",
        "option": "take_over_the_podcast",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "A Word from Our Sponsor",
    "description": "Since you took over your cousin's podcast, people have actually been listening. **The carpet shop** wants to sponsor the next episode, and your cousin is hopping with excitement.",
    "options": [
        {
            "label": "Read the advert properly",
            "description": "Your best carpet voice",
            "critical_success": "Your reading is so rich and smooth that rugs sell out. The fee doubles.",
            "success": "A smooth advert and a fair fee.",
            "mild_success": "You get through it, though you say 'underpants' for 'underlay'.",
            "mild_failure": "You can't stop giggling at 'shag pile'.",
            "failure": "You read the rival's prices by mistake.",
            "critical_failure": "Your improvised joke about their fitter costs you the deal and a box of apology biscuits.",
            "effects": {"social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+L", "success": "+M", "mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Turn it down",
            "description": "The show isn't for sale",
            "critical_success": "Listeners love your principles. They send in so many gifts that the box won't close.",
            "success": "Your cousin sighs, then agrees. The show stays yours.",
            "mild_success": "Your cousin agrees, sulkily.",
            "mild_failure": "Your cousin takes the sponsorship anyway.",
            "failure": "The carpet shop tells the town you think you're too good.",
            "critical_failure": "Your cousin walks off with the microphone, after you've paid for half of it.",
            "effects": {"happiness": "+M", "stress": "-S"},
            "failure_effects": {"social": "-S", "stress": "+S"},
            "conduct": "honest",
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Let your cousin do it",
            "description": "Share the glory",
            "critical_success": "Your cousin does it brilliantly and hugs you in front of everyone. The fee is split.",
            "success": "A happy cousin and a decent episode.",
            "mild_success": "It's a long advert, but a sincere one.",
            "mild_failure": "Your cousin reads the terms and conditions aloud.",
            "failure": "Listeners switch off halfway.",
            "critical_failure": "Your cousin knocks a drink into the laptop and you share the repair.",
            "effects": {"social": "+M", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "kind",
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
    ],
}
