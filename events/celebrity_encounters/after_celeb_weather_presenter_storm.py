# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   celeb_weather_presenter_storm [celebrity_encounters/weather_presenter_storm.py]: hide_in_the_cupboard_under_the_stairs on a win (in 2 to 8 days)
# --- End of story links ---

# Follows celeb_weather_presenter_storm, when "hide_in_the_cupboard_under_the_stairs" went well.

EVENT = {
    "id": "after_celeb_weather_presenter_storm",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "celeb_weather_presenter_storm",
        "option": "hide_in_the_cupboard_under_the_stairs",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Survivor's Segment",
    "description": "You waited out Gale Thunderbuns' tornado, safe and quite cosy, in the cupboard under the stairs. Now she wants you on the evening news as **'The Survivor'**, and she'd like you to look more blown about by the wind.",
    "options": [
        {
            "label": "Play it up",
            "description": "Mess up your hair and shake.",
            "critical_success": "Your performance is so moving that Gale weeps on air, and the station pays you handsomely for a repeat.",
            "success": "An exciting interview. You get a fee for appearing and a free raincoat.",
            "mild_success": "You shake a bit too much and they cut most of it.",
            "mild_failure": "You're asked what colour the tornado was, and freeze.",
            "failure": "Your own video from the cupboard shows you eating biscuits.",
            "critical_failure": "They use a leaf blower to make wind and it takes your eyebrows off.",
            "effects": {"money": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "checks": {"social": 1},
            "conduct": "shifty",
        },
        {
            "label": "Tell it straight",
            "description": "It was quite nice in there.",
            "critical_success": "Your calm advice is so popular that the council asks you to write the town's storm leaflet, for a fee.",
            "success": "Viewers love it. Sales of torches soar.",
            "mild_success": "Gale looks disappointed, but runs it anyway.",
            "mild_failure": "They play loud wind noise over your words.",
            "failure": "Gale talks over you for the whole four minutes.",
            "critical_failure": "She says on live TV that you don't believe in storms.",
            "effects": {"stress": "-M", "intelligence": "+S"},
            "failure_effects": {"stress": 20},
            "conduct": "honest",
            "money_gained": {"critical_success": "+M"},
        },
        {
            "label": "Get back in the cupboard",
            "description": "It's been good to you before.",
            "critical_success": "You find a second radio, a tin of shortbread and total contentment. Gale interviews the door and gives up.",
            "success": "She goes away. The cupboard is still lovely.",
            "mild_success": "She only gets one shot of your sock.",
            "mild_failure": "She climbs in too.",
            "failure": "The cameraman climbs in too, with the camera.",
            "critical_failure": "The door sticks, and she reports it as a rescue live for three hours.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
        },
    ],
}
