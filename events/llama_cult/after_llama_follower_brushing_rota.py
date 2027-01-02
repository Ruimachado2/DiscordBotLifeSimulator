# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   llama_follower_brushing_rota [llama_cult/follower_brushing_rota.py]: swap_turns_with_someone_keen on a win (in 2 to 8 days)
# --- End of story links ---

# Follows llama_follower_brushing_rota, when "swap_turns_with_someone_keen" went well.

EVENT = {
    "id": "after_llama_follower_brushing_rota",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "conditions": {
        "flags": ["llama_follower"],
    },
    "after": {
        "event": "llama_follower_brushing_rota",
        "option": "swap_turns_with_someone_keen",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Keeper of the Rota",
    "description": "You got out of brushing Bartholomew so smoothly that the hall thinks you have a gift. A robe has arrived with a ruler, forty names and a request: **will you write the next list of who brushes when?**",
    "options": [
        {
            "label": "Make it very, very fair",
            "key": "make_it_scrupulously_fair",
            "description": "Everyone gets one turn each",
            "critical_success": "It's so fair that people weep. You're thanked in the group hum at the end of meetings for a month.",
            "success": "A tidy rota and no complaints.",
            "mild_success": "Only two people want to swap.",
            "mild_failure": "Somebody can't do Tuesdays. Nor can anyone else.",
            "failure": "You've put one man down twice on the same day.",
            "critical_failure": "The hall splits into two rotas and both blame you.",
            "effects": {"intelligence": "+S", "social": "+M"},
            "failure_effects": {"stress": "+M"},
            "checks": {"intelligence": 1},
            "conduct": "honest",
            "standing": {
                "critical_success": {"cult": "+2"},
                "success": {"cult": "+1"},
                "critical_failure": {"cult": "-2"},
            },
        },
        {
            "label": "Leave your name off",
            "description": "Nice when you hold the pen",
            "critical_success": "Nobody notices, and somebody gives you flapjacks for your hard work.",
            "success": "Nobody notices.",
            "mild_success": "One elder raises an eyebrow and lets it go.",
            "mild_failure": "You're asked, humbly, where you are.",
            "failure": "Your name is added in larger letters.",
            "critical_failure": "You're given every Sunday, the hooves and the back end.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
            "standing": {"failure": {"cult": "-1"}, "critical_failure": {"cult": "-2"}},
        },
        {
            "label": "Say you're not organised enough",
            "description": "Humility is always welcome",
            "critical_success": "Such humility. They give you a card medal and no work whatsoever.",
            "success": "They understand completely and take the ruler back.",
            "mild_success": "They accept, but you must rule the lines.",
            "mild_failure": "They say the unfit are just who they want.",
            "failure": "Your modesty is judged to be showing off.",
            "critical_failure": "They give you three jobs: Deputy, Second Deputy and making the tea.",
            "effects": {"stress": "-S"},
            "failure_effects": {"stress": 15},
            "checks": {"social": 1},
            "standing": {"critical_success": {"cult": "+1"}, "critical_failure": {"cult": "-1"}},
        },
    ],
}
