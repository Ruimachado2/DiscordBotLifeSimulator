# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   after_fitness_lycra_club_ride [fitness/after_fitness_lycra_club_ride.py]: train_in_secret_first on a win (in 2 to 8 days)
# --- End of story links ---

# Follows after_fitness_lycra_club_ride, when "train_in_secret_first" went well.

EVENT = {
    "id": "then_fitness_lycra_club_ride",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "after_fitness_lycra_club_ride",
        "option": "train_in_secret_first",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "stages": [
        "young_adult",
        "adult",
        "senior",
    ],
    "title": "Keith Hands Over the Map",
    "description": "You **kept up with the main group** after all that secret training, and Big Keith has not forgotten. He has turned up holding a laminated map. 'Route leader next Sunday,' he says. 'We've all voted.'",
    "options": [
        {
            "label": "Plan a brand new route",
            "description": "Show them somewhere they've never been.",
            "critical_success": "Your route has great views, no holes in the road and a tea room nobody knew about. Keith almost cries.",
            "success": "A grand ride. They ask for the same one again.",
            "mild_success": "A good route with one field in it.",
            "mild_failure": "You miss a turn and add nine miles.",
            "failure": "The route ends at a locked gate and a long silence from all the people in lycra.",
            "critical_failure": "You lead the whole club into a ford. Keith's phone does not survive, and he sends you the bill.",
            "effects": {"social": "+M", "fitness": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M", "social": "-S"},
            "checks": {"intelligence": 1},
            "money_lost": {"critical_failure": "-M"},
        },
        {
            "label": "Lead at a gentle pace",
            "description": "Nobody gets left behind.",
            "critical_success": "The slowest riders are so happy that they buy you lunch and name the café table after you.",
            "success": "Everyone finishes together, which has never happened before.",
            "mild_success": "Most are content. The fast ones ride circles round you.",
            "mild_failure": "You go so slowly that a pensioner on a shopping bike overtakes.",
            "failure": "Keith keeps drifting ahead and you keep calling him back like a dog.",
            "critical_failure": "The club splits in three and each part blames you.",
            "effects": {"social": "+M", "happiness": "+S", "fitness": "+S"},
            "failure_effects": {"stress": "+S", "social": "-S"},
            "conduct": "kind",
        },
        {
            "label": "Hand the map back",
            "description": "Fame was never the point.",
            "critical_success": "Keith is deeply moved by your humility and gives you his second-best water bottle.",
            "success": "He understands. You ride in the middle, happy.",
            "mild_success": "He accepts, but leaves the map on your mat just in case.",
            "mild_failure": "The club takes it as a sign you think their routes are dull.",
            "failure": "Keith explains the honour you have refused for a full hour.",
            "critical_failure": "The vote is held again and you win it by more.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
        },
    ],
}
