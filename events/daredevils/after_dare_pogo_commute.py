# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   dare_pogo_commute [daredevils/pogo_commute.py]: pogo_all_the_way_to_town on a win (in 2 to 8 days)
# May book:
#   then_dare_pogo_commute [daredevils/then_dare_pogo_commute.py]: lead_the_bounce_to_town on a loss (in 2 to 8 days)
# --- End of story links ---

# Follows dare_pogo_commute, when "pogo_all_the_way_to_town" went well.

EVENT = {
    "id": "after_dare_pogo_commute",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "dare_pogo_commute",
        "option": "pogo_all_the_way_to_town",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
    ],
    "title": "The Pogo Following",
    "description": "You bounced **all the way to town** on a traffic-cone orange pogo stick, and people saw. This morning five strangers with pogo sticks are waiting outside, ringing little bells.",
    "options": [
        {
            "label": "Lead the bounce to town",
            "description": "A leader is born.",
            "critical_success": "The procession stops traffic in the nicest way. A baker hands buns to everyone as they bounce past.",
            "success": "You lead them there and back. It is noisy and wonderful.",
            "mild_success": "Three of them keep up. The other two get the bus.",
            "mild_failure": "Your legs give up first, in front of your own followers.",
            "failure": "Somebody bounces into you and the whole line goes over like skittles.",
            "critical_failure": "The procession bounces through a flower show and nobody there will forget your face.",
            "effects": {"fitness": "+M", "social": "+M"},
            "failure_effects": {"health": "-S"},
            "checks": {"fitness": 1},
            "standing": {"critical_failure": {"neighbours": "-1"}},
        },
        {
            "label": "Start a pogo club with a fee",
            "description": "Make it official.",
            "critical_success": "Twenty people join in a week and one sews you a presidential sash.",
            "success": "Subscriptions roll in and the club meets on Saturdays.",
            "mild_success": "Four members pay, one in advance and three in theory.",
            "mild_failure": "The committee argues about bells for a whole evening.",
            "failure": "A rival club starts across the road, with better bells.",
            "critical_failure": "A member sends you the bill for a broken greenhouse, with a photo of them mid-bounce through it.",
            "effects": {"money": "+M", "stress": "+S"},
            "failure_effects": {"stress": 20},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Stop at your best",
            "key": "retire_at_the_top",
            "description": "One perfect journey is enough.",
            "critical_success": "You hang the stick above the door. Visitors ask to hear the story, and you tell it beautifully.",
            "success": "They respect your decision and bounce off without you.",
            "mild_success": "They go, one of them sniffing a little.",
            "mild_failure": "They stay on the pavement ringing their bells until teatime.",
            "failure": "They say you could only ever do it once.",
            "critical_failure": "They vote in a new leader, who is clearly much worse, and tells people he taught you.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
