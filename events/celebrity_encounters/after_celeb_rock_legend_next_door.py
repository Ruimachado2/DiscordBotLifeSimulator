# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   celeb_rock_legend_next_door [celebrity_encounters/rock_legend_next_door.py]: join_the_jam_session on a win (in 2 to 8 days)
# May book:
#   then_celeb_rock_legend_next_door [celebrity_encounters/then_celeb_rock_legend_next_door.py]: calm_his_nerves on a win (in 2 to 8 days)
# --- End of story links ---

# Follows celeb_rock_legend_next_door, when "join_the_jam_session" went well.

EVENT = {
    "id": "after_celeb_rock_legend_next_door",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "celeb_rock_legend_next_door",
        "option": "join_the_jam_session",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "adult",
        "senior",
    ],
    "title": "Grizzle Wants a Word",
    "description": "Since you **played music with Grizzle Thornbury** late at night, he thinks you are one of his band. He's at the door holding a bagpipe case: he's been asked to play the village fete, and he's nervous.",
    "options": [
        {
            "label": "Play the fete with him",
            "description": "Tambourine at the ready",
            "critical_success": "The fete has never seen anything like it. Grizzle weeps into the tombola and splits the fee with you.",
            "success": "A roaring success, with a share of the takings.",
            "mild_success": "It's loud, and most of the marquee stays up.",
            "mild_failure": "You lose the beat and he follows you off it.",
            "failure": "The stage fireworks set fire to the party flags.",
            "critical_failure": "A terrible screech from the speakers knocks down the cake tent and you both get the bill.",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "money_lost": {"critical_failure": -200},
        },
        {
            "label": "Calm his nerves",
            "description": "Tea and a pep talk",
            "critical_success": "He plays as well as when he was young and tells the whole fete it's thanks to you. You get a signed guitar pick.",
            "success": "He settles, smiles and plays nicely.",
            "mild_success": "He settles after the third biscuit.",
            "mild_failure": "Your pep talk mentions how many people will be there.",
            "failure": "He hides in your shed all afternoon.",
            "critical_failure": "He decides to retire again, in your front room, with the bagpipes.",
            "effects": {"social": "+M", "stress": "-S"},
            "failure_effects": {"stress": 20},
            "conduct": "kind",
        },
        {
            "label": "Suggest something quieter",
            "description": "Soft music, without electric guitars",
            "critical_success": "His gentle tune makes the vicar cry and the whole street sleeps soundly. They thank you for weeks.",
            "success": "A sweet, soft set and grateful ears.",
            "mild_success": "It's quiet until the last number.",
            "mild_failure": "He thinks you've called him too old.",
            "failure": "He plays quietly, but from your roof.",
            "critical_failure": "He is deeply offended and practises at full volume under your window.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "happiness": "-S"},
            "standing": {"critical_success": {"neighbours": "+2"}, "success": {"neighbours": "+1"}},
        },
    ],
}
