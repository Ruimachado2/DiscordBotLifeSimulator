# --- Story links (written by writer_tools.story_links: don't edit) ---
# Follows:
#   geese_lost_gosling [geese/lost_gosling.py]: entertain_it_until_someone_comes on a win (in 2 to 8 days)
# --- End of story links ---

# Follows geese_lost_gosling, when "entertain_it_until_someone_comes" went well.

EVENT = {
    "id": "after_geese_lost_gosling",
    "followup_only": True,
    "once": True,
    "can_wait": True,
    "after": {
        "event": "geese_lost_gosling",
        "option": "entertain_it_until_someone_comes",
        "outcome": "win",
        "in_days": [2, 8],
    },
    "title": "A Rosette in the Post",
    "description": "You looked after a lost baby goose in a tiny rosette, and it went home safe and well. This morning a **second tiny rosette** arrived, addressed to you, with a card reading 'Acting Minder, Second Class'.",
    "options": [
        {
            "label": "Wear it proudly",
            "description": "Pin it on and see what happens",
            "critical_success": "Geese stand aside for you all day, and a baker's van waits while you cross. You have never felt so important.",
            "success": "A passing goose inspects the rosette and nods. You walk a little taller.",
            "mild_success": "One goose nods. Another asks you to hold its crust for an hour.",
            "mild_failure": "You are now expected to mind anything small with feathers. You mind a very cross one until teatime.",
            "failure": "You wear it upside down. A goose explains this at length, loudly, outside the shop.",
            "critical_failure": "It turns out to be a summons to mind eleven goslings at once. They go in your hat, your bag and your shoes.",
            "effects": {"happiness": "+M", "social": "+S"},
            "failure_effects": {"stress": "+M"},
            "standing": {
                "critical_success": {"geese": "+1"},
                "success": {"geese": "+1"},
                "failure": {"geese": "-1"},
            },
        },
        {
            "label": "Send it back politely",
            "description": "You aren't looking for a post",
            "critical_success": "Your note is so gracious that the rosette comes back framed, as a keepsake with no duties at all.",
            "success": "The return is accepted with a small bow. You are free.",
            "mild_success": "It is accepted, but your name is pencilled in for 'emergencies'.",
            "mild_failure": "Your note is returned with the spelling corrected.",
            "failure": "Sending back a rosette is not done. A goose stares through your window all evening.",
            "critical_failure": "You post it second class. The insult is noted, underlined and read out.",
            "effects": {"stress": "-S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "conduct": "honest",
            "standing": {"critical_failure": {"geese": "-2"}, "failure": {"geese": "-1"}},
        },
        {
            "label": "Ask about the pay",
            "description": "A minder has to eat",
            "critical_success": "There is a wage, in old coins, backdated to the day you met. You don't argue.",
            "success": "You are paid one small, shiny coin for past services.",
            "mild_success": "The wage is half a seed cake. You take it.",
            "mild_failure": "The wage is 'the honour'. You are told the honour is enormous.",
            "failure": "Asking is very rude. A goose takes the rosette back with its beak.",
            "critical_failure": "You are billed for the rosette, the ribbon and the pin.",
            "effects": {"money": "+S", "happiness": "+S"},
            "failure_effects": {"stress": "+S"},
            "money_gained": {"mild_success": "+XS"},
            "money_lost": {"critical_failure": "-S"},
        },
    ],
}
