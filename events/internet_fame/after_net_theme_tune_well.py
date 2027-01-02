# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   net_theme_tune [internet_fame/theme_tune.py]: play_along on a win (in 2 to 8 days)
# --- End of story links ---

# Follows net_theme_tune, when "play_along" went well.

EVENT = {
    "id": "after_net_theme_tune_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "net_theme_tune",
        "option": "play_along",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "teen",
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Season Two",
    "description": "You **played along** with your own theme tune, and the audience has grown attached. The stranger with the camera has asked, rather shyly, for a proper second season with a plot.",
    "options": [
        {
            "label": "Give them a plot",
            "description": "The sausage roll goes missing",
            "critical_success": "The finale draws half the town to the bus stop, and the bakery sponsors the next series.",
            "success": "A gripping story in three parts. You're stopped for autographs.",
            "mild_success": "Episode one is strong. The rest is mainly waiting for the bus.",
            "mild_failure": "You act so hard that people ask if you're unwell.",
            "failure": "The bus comes early and ruins the big scene, three days running.",
            "critical_failure": "Your dramatic slow-motion collision with a bin is very real, and so is the plaster cast.",
            "effects": {"happiness": "+M", "social": "+M"},
            "failure_effects": {"stress": "+M", "health": "-XS"},
            "money_gained": {"critical_success": "+M", "success": "+S"},
            "critical_failure_effects": {"health": -30},
        },
        {
            "label": "Keep it real",
            "description": "Just you and a bus stop",
            "critical_success": "Viewers find your honest little waits very calming. A gentle, loyal following calls it art.",
            "success": "Nothing happens, beautifully, and people love it.",
            "mild_success": "A few drift off, but the faithful stay.",
            "mild_failure": "You become so aware of your walk that you forget how.",
            "failure": "The comments call it 'the dull season'.",
            "critical_failure": "You're filmed with your finger up your nose, set to violins.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"happiness": "-S"},
            "conduct": "honest",
        },
        {
            "label": "Ask to direct",
            "description": "Your vision, your angles",
            "critical_success": "Your direction is superb and a film club gives you a small cash prize.",
            "success": "You take charge and the whole thing looks twice as grand.",
            "mild_success": "It's fine, though the stranger misses his old shots.",
            "mild_failure": "You demand forty takes of crossing the road.",
            "failure": "The stranger quits and takes the music with him.",
            "critical_failure": "You knock the camera into the gutter while demonstrating, and replace it.",
            "effects": {"intelligence": "+S", "social": "+XS"},
            "failure_effects": {"stress": "+M", "social": "-XS"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"critical_failure": "-M"},
        },
    ],
}
