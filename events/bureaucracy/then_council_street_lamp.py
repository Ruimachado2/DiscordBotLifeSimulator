# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_council_street_lamp [bureaucracy/after_council_street_lamp.py]: take_the_lamp_s_side on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_council_street_lamp, when "take_the_lamp_s_side" went well.

EVENT = {
    "id": "then_council_street_lamp",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_council_street_lamp",
        "option": "take_the_lamp_s_side",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "The Lamp's Last Week",
    "description": "You **kept the blinking lamp company** and it calmed down. Now there's a notice tied round its middle: the council means to replace it with a sensible new one.",
    "options": [
        {
            "label": "Start a petition",
            "description": "The lamp can't sign, so you will.",
            "critical_success": "The whole street signs. Mayor {mayor} spares the lamp and it shines warmly on your window from then on.",
            "success": "Enough names. The lamp stays.",
            "mild_success": "The lamp gets a month's grace.",
            "mild_failure": "You collect signatures mostly from people who want it gone.",
            "failure": "Your pen runs out under the dodgy light.",
            "critical_failure": "The council reads it and brings the date forward.",
            "effects": {"social": "+S", "happiness": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "kind",
            "standing": {"critical_success": {"neighbours": "+1"}},
        },
        {
            "label": "Sit under it until they give up",
            "description": "A flask, a blanket and stubbornness.",
            "critical_success": "The workmen share your flask, hear the story and quietly drive away. The lamp glows like a sunrise.",
            "success": "They decide to do another lamp instead.",
            "mild_success": "They'll come back another day.",
            "mild_failure": "You miss them while fetching a biscuit.",
            "failure": "It's bitterly cold and they're very patient.",
            "critical_failure": "They lift you, chair and all, and you're fined for obstructing a post.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"health": "-S"},
            "checks": {"health": 1},
            "money_lost": {"critical_failure": "-S"},
        },
        {
            "label": "Give it a proper send-off",
            "description": "Everything has its time.",
            "critical_success": "A candlelit farewell, with speeches. The lamp gives one perfect blink, and you're allowed to keep the bulb.",
            "success": "A gentle goodbye. You feel at peace.",
            "mild_success": "It's a small send-off, but heartfelt.",
            "mild_failure": "Nobody else comes.",
            "failure": "The new lamp is installed halfway through your speech.",
            "critical_failure": "The old lamp bursts on the last line and you have to sweep up.",
            "effects": {"stress": "-M"},
            "failure_effects": {"happiness": "-S"},
        },
    ],
}
