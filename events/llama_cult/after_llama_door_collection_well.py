# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   llama_door_collection [llama_cult/door_collection.py]: pretend_nobody_s_in on a win (in 2 to 8 days)
# --- End of story links ---

# Follows llama_door_collection, when "pretend_nobody_s_in" went well.

EVENT = {
    "id": "after_llama_door_collection_well",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "llama_door_collection",
        "option": "pretend_nobody_s_in",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "The Humble Household",
    "description": "You **pretended nobody was in** so well that the collectors left happy enough. Now a card on the mat says your home has been nominated for 'Humblest Doorstep' and judges are coming.",
    "options": [
        {
            "label": "Carry on being out",
            "description": "Hide until the judging is over",
            "critical_success": "You are so absent that you win outright. The prize is left quietly on the step: a hamper and complete peace.",
            "success": "They admire the silence, award a rosette and go.",
            "mild_success": "Runner-up. A doorstep two roads over was emptier.",
            "mild_failure": "You cough. The judges note it sadly.",
            "failure": "They watch you crawl past the window.",
            "critical_failure": "You trip over the hoover, shout and win 'Loudest'.",
            "effects": {"stress": "-M", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "shifty",
        },
        {
            "label": "Open up and decline",
            "description": "No prize, please",
            "critical_success": "Refusing the prize is so humble that they're lost for words and leave you a whole tin of flapjacks.",
            "success": "They accept your refusal with admiration and depart.",
            "mild_success": "They nod, then ask if you've any little worries for the basket.",
            "mild_failure": "They decide you're only saying no to look humble, and talk it over for a long while.",
            "failure": "You decline too grandly, with a speech.",
            "critical_failure": "They come in to discuss it and stay until your kettle gives up.",
            "effects": {"social": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+M"},
            "conduct": "honest",
        },
        {
            "label": "Smarten the step",
            "description": "Go for glory",
            "critical_success": "Your doormat is so perfectly shabby it moves a judge to tears. They make you take a small cash prize.",
            "success": "Your nicely scruffy step wins you third place and a bun.",
            "mild_success": "They like it, but think you tried too hard.",
            "mild_failure": "The new plant pot is judged to be showing off.",
            "failure": "A polished door knocker causes real upset.",
            "critical_failure": "Your gleaming step is declared an insult to the llama, and a leaflet campaign begins.",
            "effects": {"happiness": "+M"},
            "failure_effects": {"happiness": "-S", "stress": "+S"},
            "money_gained": {"critical_success": "+S"},
            "money_lost": {"failure": "-XS", "critical_failure": "-S"},
        },
    ],
}
